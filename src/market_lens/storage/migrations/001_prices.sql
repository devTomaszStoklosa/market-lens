CREATE TABLE daily_prices (
    instrument_id VARCHAR NOT NULL,
    provider VARCHAR NOT NULL,
    adjustment VARCHAR NOT NULL,
    session_date DATE NOT NULL,
    close_price DECIMAL(24, 8) NOT NULL CHECK (close_price > 0),
    currency VARCHAR NOT NULL,
    fetched_at TIMESTAMPTZ NOT NULL,
    revision BIGINT NOT NULL CHECK (revision > 0),
    PRIMARY KEY (instrument_id, provider, adjustment, session_date)
);
