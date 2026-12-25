-- Upgrades an existing expensetracker database without erasing it. Run it once.
-- Back up first: mariadb-dump -u root -p expensetracker > backup.sql
--
-- It stops with an error if the old bugs left rows that break the new rules.
-- These queries find them. Fix or delete those rows, then run this file again:
--   SELECT * FROM expense WHERE amount <= 0;
--   SELECT * FROM pays WHERE payed < 0 OR payed > total;
--   SELECT userid, groupid, COUNT(*) FROM user_group GROUP BY userid, groupid HAVING COUNT(*) > 1;
--   SELECT expenseid, userid, COUNT(*) FROM pays GROUP BY expenseid, userid HAVING COUNT(*) > 1;
--
-- Expenses recorded before the upgrade keep the rounded shares they were saved with.
USE expensetracker;

ALTER TABLE expense
  MODIFY amount DECIMAL(12,2) NOT NULL,
  ADD CONSTRAINT IF NOT EXISTS expense_amount_ck CHECK (amount > 0);

ALTER TABLE user_group
  ADD PRIMARY KEY IF NOT EXISTS (userid, groupid);

ALTER TABLE pays
  MODIFY payed DECIMAL(12,2) NOT NULL,
  MODIFY total DECIMAL(12,2) NOT NULL,
  ADD PRIMARY KEY IF NOT EXISTS (expenseid, userid),
  ADD CONSTRAINT IF NOT EXISTS pays_payed_ck CHECK (payed >= 0 AND payed <= total);
