-- schema.sql: PostgreSQL schema for Shoe Recommendation System

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    typical_usage VARCHAR(100)
);

CREATE TABLE shoes (
    shoe_id SERIAL PRIMARY KEY,
    brand VARCHAR(50),
    model VARCHAR(50),
    type VARCHAR(50),
    material VARCHAR(50),
    color VARCHAR(30),
    size FLOAT,
    care_requirements TEXT
);

CREATE TABLE user_interactions (
    interaction_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    shoe_id INT REFERENCES shoes(shoe_id),
    interaction_type VARCHAR(20), -- viewed, purchased, wishlist
    interaction_date DATE
);

CREATE TABLE care_history (
    care_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    shoe_id INT REFERENCES shoes(shoe_id),
    care_mode VARCHAR(50),
    care_date DATE
);

CREATE TABLE recommendations (
    rec_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    shoe_id INT REFERENCES shoes(shoe_id),
    recommended_on DATE
);
