INSERT INTO agents (first_name, last_name, license_number)
VALUES
('Rakesh','Das','LIC-201'),
('Megha','Sharma','LIC-202'),
('Arjun','Kalita','LIC-203'),
('Neha','Roy','LIC-204'),
('Sanjay','Gupta','LIC-205'),
('Rahul','Jain','LIC-206'),
('Vikas','Singh','LIC-207'),
('Pooja','Sen','LIC-208'),
('Amit','Verma','LIC-209'),
('Karan','Mehta','LIC-210');
-- Insert Phone Numbers for Agents
INSERT INTO phone_agents (phone_no, agent_id) 
VALUES

('9876500001',1),
('9876500002',2),
('9876500003',3),
('9876500004',4),
('9876500005',5),
('9876500006',6),
('9876500007',7),
('9876500008',8),
('9876500009',9),
('9876500010',10);

-- Insert Emails for Agents
INSERT INTO email_agents (email_id, agent_id) 
VALUES
('rakesh.das@estate.com',1),
('megha.sharma@estate.com',2),
('arjun.kalita@estate.com',3),
('neha.roy@estate.com',4),
('sanjay.gupta@estate.com',5),
('rahul.jain@estate.com',6),
('vikas.singh@estate.com',7),
('pooja.sen@estate.com',8),
('amit.verma@estate.com',9),
('karan.mehta@estate.com',10);

-- 2. Insert 15 Clients
INSERT INTO clients (first_name, last_name) 
VALUES
    ('Liam',      'Martinez'),
    ('Emma',      'Robinson'),
    ('Noah',      'Clark'),
    ('Ava',       'Rodriguez'),
    ('Elijah',    'Lewis'),
    ('Mia',       'Lee'),
    ('Lucas',     'Walker'),
    ('Charlotte', 'Hall'),
    ('Mason',     'Allen'),
    ('Amelia',    'Young'),
    ('Ethan',     'King'),
    ('Harper',    'Wright'),
    ('Alexander', 'Scott'),
    ('Evelyn',    'Torres'),
    ('Henry',     'Nguyen');

-- Insert Phone Numbers for Clients
INSERT INTO phone_clients (phone_no, client_id) 
VALUES
    ('555-0201', 1),
    ('555-0202', 2),
    ('555-0203', 3),
    ('555-0204', 4),
    ('555-0205', 5),
    ('555-0206', 6),
    ('555-0207', 7),
    ('555-0208', 8),
    ('555-0209', 9),
    ('555-0210', 10),
    ('555-0211', 11),
    ('555-0212', 12),
    ('555-0213', 13),
    ('555-0214', 14),
    ('555-0215', 15);

-- Insert Emails for Clients
INSERT INTO email_clients (email_id, client_id) 
VALUES
    ('liam.m@client.com',      1),
    ('emma.r@client.com',      2),
    ('noah.c@client.com',      3),
    ('ava.r@client.com',       4),
    ('elijah.l@client.com',    5),
    ('mia.l@client.com',       6),
    ('lucas.w@client.com',     7),
    ('charlotte.h@client.com', 8),
    ('mason.a@client.com',     9),
    ('amelia.y@client.com',    10),
    ('ethan.k@client.com',     11),
    ('harper.w@client.com',    12),
    ('alexander.s@client.com', 13),
    ('evelyn.t@client.com',    14),
    ('henry.n@client.com',     15);

-- 3. Insert 40 Properties (All in Guwahati)
INSERT INTO properties (agent_id, street_name, locality, city, property_type, size_sqft, bedrooms, bathrooms, year_built, status) 
VALUES
    -- Properties for Agent 1 (To be sold later)
    (1, 'GS Road',          'Christian Basti', 'Guwahati', 'apartment',  850.50, 2, 1, 2015, 'Available'),
    (1, 'Byelane 2',        'Beltola',         'Guwahati', 'house',     2100.00, 4, 3, 1998, 'Available'),
    (1, 'RGB Road',         'Zoo Road',        'Guwahati', 'house',     1800.75, 3, 2, 2005, 'Available'),
    (1, 'RP Road',          'Ganeshguri',      'Guwahati', 'apartment',  950.00, 2, 2, 2020, 'Available'),
    (1, 'MG Road',          'Uzan Bazaar',     'Guwahati', 'house',     1500.00, 3, 2, 1950, 'Available'),
    (1, 'GNB Road',         'Silpukhuri',      'Guwahati', 'apartment', 1100.25, 2, 2, 2018, 'Available'),
    (1, 'Maniram Dewan Rd', 'Chandmari',       'Guwahati', 'house',     2400.00, 4, 3, 2010, 'Available'),
    (1, 'Hem Baruah Rd',    'Fancy Bazaar',    'Guwahati', 'house',     3200.50, 5, 4, 2022, 'Available'),
    (1, 'AT Road',          'Paltan Bazaar',   'Guwahati', 'apartment',  750.00, 1, 1, 2019, 'Available'),
    (1, 'AK Azad Road',     'Rehabari',        'Guwahati', 'apartment', 1250.00, 3, 2, 2017, 'Available'),

    -- Properties for Agent 2 (To be rented later)
    (2, 'VIP Road',           'Six Mile',      'Guwahati', 'house',     1900.00, 3, 2, 2000, 'Available'),
    (2, 'Sijubari Road',      'Hatigaon',      'Guwahati', 'apartment', 1050.00, 2, 1, 2012, 'Available'),
    (2, 'Lokhra Road',        'Lokhra',        'Guwahati', 'house',     2600.50, 4, 3, 2016, 'Available'),
    (2, 'DK Road',            'Bhangagarh',    'Guwahati', 'house',     1700.00, 3, 2, 1985, 'Available'),
    (2, 'Dakhingaon Rd',      'Kahilipara',    'Guwahati', 'apartment',  900.25, 1, 1, 2021, 'Available'),
    (2, 'NH-27 Bypass',       'Garchuk',       'Guwahati', 'house',     1400.00, 2, 1, 1940, 'Available'),
    (2, 'Jayanagar Chariali', 'Jayanagar',     'Guwahati', 'apartment', 1150.75, 2, 2, 2014, 'Available'),
    (2, 'Basistha Road',      'Basistha',      'Guwahati', 'house',     2800.00, 4, 3, 2008, 'Available'),
    (2, 'Noonmati Sector 1',  'Noonmati',      'Guwahati', 'house',     3100.50, 5, 4, 2019, 'Available'),
    (2, 'Narengi Tinali',     'Narengi',       'Guwahati', 'apartment',  800.00, 1, 1, 2010, 'Available'),

    -- Properties for Agent 3 (Will remain Available/Standby)
    (3, 'Pandu Port Road',    'Maligaon',       'Guwahati', 'apartment', 1300.00, 2, 2, 2018, 'Available'),
    (3, 'AEC Road',           'Jalukbari',      'Guwahati', 'apartment',  950.50, 1, 1, 2005, 'Available'),
    (3, 'Fatasil Road',       'Fatasil Ambari', 'Guwahati', 'house',     2200.00, 3, 2, 1975, 'Standby'),
    (3, 'BKB Road',           'Panbazar',       'Guwahati', 'house',     4500.00, 5, 4, 2010, 'Available'),
    (3, 'Hengrabari Road',    'Hengrabari',     'Guwahati', 'apartment', 1100.00, 2, 1, 1999, 'Available'),
    (3, 'Bhetapara Chariali', 'Bhetapara',      'Guwahati', 'house',     1800.25, 3, 2, 1960, 'Standby'),
    (3, 'Gotanagar Road',     'Gotanagar',      'Guwahati', 'house',     3500.00, 4, 3, 1988, 'Available'),
    (3, 'Airport Road',       'Borjhar',        'Guwahati', 'house',     2000.50, 3, 2, 1955, 'Available'),
    (3, 'Azara Chariali',     'Azara',          'Guwahati', 'apartment',  850.00, 1, 1, 1900, 'Available'),
    (3, 'Dharapur Tinali',    'Dharapur',       'Guwahati', 'apartment', 1400.00, 2, 2, 2022, 'Available'),

    -- Properties for Agent 4 (Will remain Available)
    (4, 'Kalapahar Road',     'Kalapahar',  'Guwahati', 'apartment', 1000.00, 1, 1, 2015, 'Available'),
    (4, 'Lalganesh Road',     'Lalganesh',  'Guwahati', 'house',     2100.50, 3, 2, 2008, 'Available'),
    (4, 'Odalbakra Road',     'Odalbakra',  'Guwahati', 'house',     1600.00, 2, 2, 1945, 'Available'),
    (4, 'Dhirenpara Road',    'Dhirenpara', 'Guwahati', 'apartment',  800.25, 2, 1, 2000, 'Available'),
    (4, 'BK Kakati Road',     'Ulubari',    'Guwahati', 'house',     2500.00, 4, 3, 2018, 'Available'),
    (4, 'Satgaon Road',       'Satgaon',    'Guwahati', 'apartment', 1200.00, 2, 2, 2020, 'Available'),
    (4, 'Panjabari Road',     'Panjabari',  'Guwahati', 'house',     1900.50, 3, 2, 2012, 'Available'),
    (4, 'Batahghuli Road',    'Batahghuli', 'Guwahati', 'house',     2800.00, 4, 3, 1970, 'Available'),
    (4, 'Jyotikuchi Road',    'Jyotikuchi', 'Guwahati', 'house',     1750.00, 3, 2, 1965, 'Available'),
    (4, 'Ghoramara Road',     'Ghoramara',  'Guwahati', 'apartment', 1500.00, 3, 2, 2021, 'Available');

-- 4. Insert 10 Sales
-- Selling properties 1 to 10. Agent ID must perfectly match the properties table (Agent 1).
INSERT INTO sales (property_id, agent_id, buyer_id, final_price, listing_date, sales_date) 
VALUES
    (1,  1, 1,   4500000.00, '2023-01-10', '2023-02-15'),
    (2,  1, 2,   8500000.00, '2023-03-01', '2023-04-20'),
    (3,  1, 3,   7200000.00, '2023-05-15', '2023-06-10'),
    (4,  1, 4,   5100000.00, '2023-07-01', '2023-08-05'),
    (5,  1, 5,   6300000.00, '2023-08-20', '2023-09-25'),
    (6,  1, 6,   5800000.00, '2023-09-10', '2023-10-15'),
    (7,  1, 7,   9500000.00, '2023-10-05', '2023-11-12'),
    (8,  1, 8,  12000000.00, '2023-11-20', '2024-01-10'),
    (9,  1, 9,   3900000.00, '2024-01-05', '2024-02-14'),
    (10, 1, 10,  6800000.00, '2024-02-01', '2024-03-01');

-- 5. Insert 10 Rentals
-- Renting properties 11 to 20. Agent is Agent 2. 
INSERT INTO rental (property_id, agent_id, tenant_id, start_date, end_date, monthly_amount, listing_date, closing_date) 
VALUES
    (11, 2, 11, '2024-01-01', '2025-01-01', 25000.00, '2023-12-01', '2023-12-20'),
    (12, 2, 12, '2024-02-01', '2025-02-01', 18000.00, '2024-01-05', '2024-01-25'),
    (13, 2, 13, '2024-03-01', '2025-03-01', 32000.00, '2024-02-10', '2024-02-28'),
    (14, 2, 14, '2024-04-01', '2025-04-01', 22000.00, '2024-03-15', '2024-03-30'),
    (15, 2, 15, '2024-05-01', '2025-05-01', 16000.00, '2024-04-05', '2024-04-20'),
    (16, 2, 1,  '2024-06-01', '2025-06-01', 20000.00, '2024-05-10', '2024-05-25'),
    (17, 2, 2,  '2024-07-01', '2025-07-01', 19000.00, '2024-06-05', '2024-06-28'),
    (18, 2, 3,  '2024-08-01', '2025-08-01', 35000.00, '2024-07-15', '2024-07-30'),
    (19, 2, 4,  '2024-09-01', '2025-09-01', 38000.00, '2024-08-10', '2024-08-25'),
    (20, 2, 5,  '2024-10-01', '2025-10-01', 15000.00, '2024-09-01', '2024-09-20');
