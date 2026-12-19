CREATE ROLE insight_reader LOGIN;
\password insight_reader
CREATE DATABASE insightai;
\connect insightai
GRANT CONNECT ON DATABASE insightai TO insight_reader;
GRANT USAGE ON SCHEMA public TO insight_reader;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO insight_reader;
ALTER ROLE insight_reader IN DATABASE insightai SET default_transaction_read_only = on;
