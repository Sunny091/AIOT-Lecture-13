-- SQLite Database Dump for data.db
-- Generated: 2025-12-11
-- Table: weather

-- Create table
CREATE TABLE weather (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    location TEXT,
    min_temp REAL,
    max_temp REAL,
    description TEXT
);

-- Insert data
INSERT INTO weather (id, location, min_temp, max_temp, description) 
VALUES (1, '北部地區', 17.0, 24.0, '今日：多雲。本週：多雲、多雲時陰短暫雨、陰短暫雨');

INSERT INTO weather (id, location, min_temp, max_temp, description) 
VALUES (2, '中部地區', 16.0, 27.0, '今日：晴時多雲。本週：晴時多雲、晴時多雲、晴時多雲');

INSERT INTO weather (id, location, min_temp, max_temp, description) 
VALUES (3, '南部地區', 18.0, 29.0, '今日：晴時多雲。本週：晴時多雲、晴時多雲、晴時多雲');

INSERT INTO weather (id, location, min_temp, max_temp, description) 
VALUES (4, '東北部地區', 18.0, 25.0, '今日：多雲短暫雨。本週：多雲短暫雨、陰有雨、陰短暫雨');

INSERT INTO weather (id, location, min_temp, max_temp, description) 
VALUES (5, '東部地區', 19.0, 25.0, '今日：多雲時晴。本週：多雲時晴、陰時多雲短暫雨、多雲時陰短暫雨');

INSERT INTO weather (id, location, min_temp, max_temp, description) 
VALUES (6, '東南部地區', 20.0, 26.0, '今日：多雲時陰。本週：多雲時陰、陰時多雲、多雲短暫雨');
