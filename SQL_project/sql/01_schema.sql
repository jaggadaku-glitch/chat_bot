CREATE TABLE client_data (
    cid SERIAL PRIMARY KEY,
    cname VARCHAR(80),
    cemail VARCHAR(120),
    cpass VARCHAR(255)
);

CREATE TABLE deal_log (
    did SERIAL PRIMARY KEY,
    cid INT REFERENCES client_data(cid),
    d_amt FLOAT,
    d_mode VARCHAR(30),
    d_flag VARCHAR(30),
    made_on TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
