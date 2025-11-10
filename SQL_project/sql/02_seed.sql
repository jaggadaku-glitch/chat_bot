INSERT INTO client_data (cname, cemail, cpass) VALUES
('Riya', 'riya@demo.com', 'r123'),
('Kabir', 'kabir@demo.com', 'k234'),
('Ira', 'ira@demo.com', 'i345');

INSERT INTO deal_log (cid, d_amt, d_mode, d_flag) VALUES
(1, 4200, 'upi', 'ok'),
(2, 20000, 'card', 'rejected'),
(3, 1500, 'online', 'ok');