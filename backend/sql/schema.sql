-- Basic schema for SAoK ERP (Postgres)
CREATE TABLE users (
  id serial primary key,
  username varchar(128) unique not null,
  password_hash varchar(256) not null,
  full_name varchar(256),
  role varchar(64),
  created_at timestamptz default now()
);

CREATE TABLE patients (
  id serial primary key,
  first_name varchar(128),
  last_name varchar(128),
  dob date,
  county varchar(128),
  diagnosis text,
  created_at timestamptz default now()
);

CREATE TABLE programs (
  id serial primary key,
  name varchar(256),
  pillar varchar(128),
  counties text[], 
  created_at timestamptz default now()
);

CREATE TABLE donations (
  id serial primary key,
  donor varchar(256),
  amount numeric(12,2),
  currency varchar(8),
  received_at timestamptz default now()
);
