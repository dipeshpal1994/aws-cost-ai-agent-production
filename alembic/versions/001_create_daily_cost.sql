
CREATE TABLE daily_cost(
 id SERIAL PRIMARY KEY,
 account_id VARCHAR(32),
 service VARCHAR(255),
 amount NUMERIC,
 created_at TIMESTAMP DEFAULT NOW()
);
