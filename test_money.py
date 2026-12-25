"""Money tests. They need a MariaDB server and only use the expensetracker_test database."""
import os
import unittest
from decimal import Decimal
from pathlib import Path
from unittest import mock

import mariadb

import api
from api import MariaDBAPI, parseAmount, splitAmount

TEST_DB = "expensetracker_test"
SERVER = {
    "user": os.environ.get("TEST_DB_USER", "root"),
    "password": os.environ.get("TEST_DB_PASSWORD", ""),
    "host": "localhost",
}
SCHEMA = Path(__file__).with_name("expensetracker.sql")
DATE = "December 20, 2026"
realConnect = mariadb.connect


class AmountTest(unittest.TestCase):
    def testParseAmount(self):
        self.assertEqual(parseAmount(" 10.5 "), Decimal("10.50"))
        self.assertEqual(parseAmount(100), Decimal("100.00"))
        for bad in ["", "abc", "0", "-5", "1.005", "nan", "inf", "1e30", None]:
            self.assertIsNone(parseAmount(bad), bad)

    def testSplitAddsUpToTheAmount(self):
        self.assertEqual(splitAmount(Decimal("100.00"), 3), [
                         Decimal("33.34"), Decimal("33.33"), Decimal("33.33")])
        for amount in ["0.01", "10.50", "99.99", "9999999999.99"]:
            for members in range(1, 12):
                shares = splitAmount(Decimal(amount), members)
                self.assertEqual(sum(shares), Decimal(amount))
                self.assertLessEqual(max(shares) - min(shares), Decimal("0.01"))


class MoneyTest(unittest.TestCase):
    def setUp(self):
        self.admin = realConnect(autocommit=True, **SERVER)
        self.addCleanup(self.admin.close)
        self.db = self.admin.cursor()
        schema = SCHEMA.read_text().replace("expensetracker", TEST_DB)
        for statement in schema.split(";"):
            if statement.strip():
                self.db.execute(statement)
        self.addCleanup(self.db.execute, f"DROP DATABASE {TEST_DB}")

        patcher = mock.patch.object(
            api.mariadb, "connect", lambda **_: realConnect(database=TEST_DB, **SERVER))
        patcher.start()
        self.addCleanup(patcher.stop)

        self.ann, self.bob, self.cat = [
            self.newUser(name) for name in ("ann", "bob", "cat")]
        self.trip = self.newGroup(self.ann, "trip", "bob", "cat")

    def newUser(self, name):
        user = MariaDBAPI()
        self.addCleanup(user.conn.close)
        user.signUp(name, name + "@example.com")
        user.signIn(name)
        user.conn.commit()
        return user

    def newGroup(self, owner, name, *members):
        owner.createGroup(name)
        groupid = self.query("SELECT MAX(groupid) FROM groupe")[0][0]
        for member in members:
            self.assertTrue(owner.addFriendToGroup(member, groupid))
        return groupid

    def query(self, sql, params=()):
        self.db.execute(sql, params)
        return self.db.fetchall()

    def shares(self, name):
        return self.query(
            "SELECT p.payed, p.total FROM pays p JOIN expense e ON p.expenseid=e.expenseid JOIN user u ON p.userid=u.userid WHERE u.username=? ORDER BY e.expenseid", (name,))

    def debt(self, user, name):
        """What user is owed by name in the trip group (negative: user owes)."""
        user.conn.commit()
        return {row[2]: row[1] for row in user.getDebtsInGroup(self.trip)}[name]

    def testExpenseKeepsEveryCent(self):
        self.assertTrue(self.ann.createExpense("dinner", "100", self.trip, DATE))
        self.assertTrue(self.ann.createExpense("snack", "10.50", self.trip, DATE))
        rows = self.query(
            "SELECT e.amount, SUM(p.total) FROM expense e JOIN pays p ON e.expenseid=p.expenseid GROUP BY e.expenseid ORDER BY e.expenseid")
        self.assertEqual(rows, [(Decimal("100.00"), Decimal("100.00")),
                                (Decimal("10.50"), Decimal("10.50"))])
        self.assertEqual(self.debt(self.ann, "bob"), Decimal("36.83"))
        self.ann.conn.commit()
        self.assertEqual(self.ann.cumulativeDebt(), 0)
        self.assertEqual(self.ann.cumulativeOwe(), Decimal("73.66"))

    def testInvalidExpenseSavesNothing(self):
        for amount in ["-90", "0", "abc", "1.005"]:
            self.assertFalse(self.ann.createExpense("bad", amount, self.trip, DATE))
        self.assertFalse(self.ann.createExpense("bad", "90", self.trip, "2026-12-20"))
        self.assertFalse(self.ann.createExpense("bad", "90", 999, DATE))
        self.ann.conn.commit()
        self.assertEqual(self.query("SELECT * FROM expense"), [])

    def testFailedSplitLeavesNoExpense(self):
        self.db.execute(
            f"CREATE TRIGGER {TEST_DB}.fail BEFORE INSERT ON {TEST_DB}.pays FOR EACH ROW BEGIN IF NEW.userid=3 THEN SIGNAL SQLSTATE '45000'; END IF; END")
        self.assertFalse(self.ann.createExpense("dinner", "90", self.trip, DATE))
        self.ann.conn.commit()
        self.assertEqual(self.query("SELECT * FROM expense"), [])
        self.assertEqual(self.query("SELECT * FROM pays"), [])

    def testSplitIncludesMemberAddedByAnotherSession(self):
        self.ann.getFriends()  # opens a snapshot without dan
        self.newUser("dan")
        self.assertTrue(self.bob.addFriendToGroup("dan", self.trip))
        self.assertTrue(self.ann.createExpense("dinner", "100", self.trip, DATE))
        self.assertEqual(self.shares("dan"), [(Decimal("0.00"), Decimal("25.00"))])

    def testPaymentCoversOldestExpensesFirst(self):
        self.ann.createExpense("new", "300", self.trip, "December 21, 2026")
        self.ann.createExpense("old", "90", self.trip, "December 1, 2026")
        self.assertTrue(self.bob.payMemberInGroup("60", self.trip, "ann"))
        self.assertEqual(self.shares("bob"), [(Decimal("30.00"), Decimal("100.00")),
                                              (Decimal("30.00"), Decimal("30.00"))])
        self.assertEqual(self.debt(self.bob, "ann"), Decimal("-70.00"))
        self.assertTrue(self.bob.payMemberInGroup("70", self.trip, "ann"))
        self.assertEqual(self.debt(self.bob, "ann"), 0)
        self.assertEqual(self.debt(self.ann, "cat"), Decimal("130.00"))

    def testRejectedPaymentsChangeNothing(self):
        self.ann.createExpense("dinner", "90", self.trip, DATE)
        for amount, name in [("30.01", "ann"), ("-5", "ann"), ("0", "ann"), ("abc", "ann"),
                             ("5", "cat"), ("5", "bob"), ("5", "nobody")]:
            self.assertFalse(self.bob.payMemberInGroup(
                amount, self.trip, name), (amount, name))
        self.assertEqual(self.shares("bob"), [(Decimal("0.00"), Decimal("30.00"))])

    def testPaymentIsLimitedToTheNetDebt(self):
        self.ann.createExpense("dinner", "90", self.trip, DATE)
        self.bob.createExpense("taxi", "30", self.trip, DATE)
        self.assertEqual(self.debt(self.bob, "ann"), Decimal("-20.00"))
        self.assertFalse(self.bob.payMemberInGroup("20.01", self.trip, "ann"))
        self.assertFalse(self.ann.payMemberInGroup("10", self.trip, "bob"))
        self.assertTrue(self.bob.payMemberInGroup("20", self.trip, "ann"))
        self.assertEqual(self.debt(self.bob, "ann"), 0)
        self.assertEqual(self.debt(self.ann, "bob"), 0)

    def testDeleteOnlyTouchesItsOwnGroup(self):
        other = self.newGroup(self.cat, "other", "bob")
        self.ann.createExpense("dinner", "90", self.trip, DATE)
        self.cat.createExpense("dinner", "80", other, DATE)
        self.assertTrue(self.ann.deleteGroupExpense("dinner", self.trip))
        self.assertEqual(self.shares("bob"), [(Decimal("0.00"), Decimal("40.00"))])
        self.assertEqual(self.query("SELECT groupid FROM expense"), [(other,)])
        self.assertFalse(self.ann.deleteGroupExpense("dinner", self.trip))

    def testDatabaseRejectsBadMoneyRows(self):
        self.ann.createExpense("dinner", "90", self.trip, DATE)
        for sql in ["UPDATE expense SET amount=-1",
                    "UPDATE pays SET payed=total+1",
                    "UPDATE pays SET payed=-1",
                    "INSERT INTO pays SELECT * FROM pays",
                    "INSERT INTO user_group SELECT * FROM user_group"]:
            with self.assertRaises(mariadb.Error, msg=sql):
                self.db.execute(sql)


if __name__ == "__main__":
    unittest.main()
