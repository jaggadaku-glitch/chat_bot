SELECT * FROM client_data;
SELECT * FROM deal_log WHERE d_flag='rejected';
UPDATE deal_log SET d_flag='watch' WHERE d_amt>10000;
DELETE FROM deal_log WHERE d_flag='watch';
