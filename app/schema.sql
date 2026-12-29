CREATE TABLE seats(
    seat_number int PRIMARY KEY,
    soldstatus text NOT NULL DEFAULT 'free'
    );

CREATE TABLE sales(
    sale_id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    buyer text NOT NULL,
    selldate timestamptz NOT NULL DEFAULT now(),
    seat_number int REFERENCES seats NOT NULL
    );

INSERT INTO seats (seat_number) VALUES (1);
