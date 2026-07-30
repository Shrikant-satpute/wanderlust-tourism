-- Tourism Management Website — sample seed data (India only)
-- Prices are in INR. Images live in static/images/<file>.

INSERT INTO categories (name, icon) VALUES
    ('Beach',     '🏖️'),
    ('Mountain',  '⛰️'),
    ('Heritage',  '🏛️'),
    ('Nature',    '🌿'),
    ('City',      '🏙️'),
    ('Adventure', '🧗');

INSERT INTO destinations
    (name, slug, category, location, price, duration, rating, image, short_description, long_description, featured)
VALUES
    ('Taj Mahal', 'taj-mahal', 'Heritage', 'Agra, Uttar Pradesh', 15000, '3 Days / 2 Nights', 4.9, 'taj-mahal.jpg',
     'Marvel at the world''s most famous monument to love, glowing white against the sky.',
     'One of the Seven Wonders of the World, the Taj Mahal is a breathtaking ivory-white marble mausoleum built by Emperor Shah Jahan in memory of his wife Mumtaz Mahal. Explore the Mughal gardens, the reflecting pools, and nearby Agra Fort on this unforgettable heritage tour.', 1),

    ('Goa Beaches', 'goa', 'Beach', 'Goa', 18000, '4 Days / 3 Nights', 4.7, 'goa.jpg',
     'Golden sands, palm trees, sunset cruises and India''s liveliest beach culture.',
     'Goa blends sun-soaked beaches with Portuguese heritage, buzzing nightlife and delicious seafood. Relax at Baga and Palolem, try water sports, visit old churches, and cruise the Mandovi river at sunset.', 1),

    ('Manali', 'manali', 'Mountain', 'Himachal Pradesh', 22000, '5 Days / 4 Nights', 4.8, 'manali.jpg',
     'Snow-capped peaks, pine forests and adventure in the heart of the Himalayas.',
     'Nestled in the Himalayas, Manali is a paradise for nature lovers and adventure seekers. Enjoy the Solang Valley, Rohtang Pass, riverside camping, paragliding and cosy mountain cafes.', 1),

    ('Jaipur', 'jaipur', 'Heritage', 'Rajasthan', 16000, '3 Days / 2 Nights', 4.6, 'jaipur.jpg',
     'The Pink City of royal palaces, mighty forts and vibrant bazaars.',
     'Jaipur, the capital of Rajasthan, dazzles with the Amber Fort, Hawa Mahal, City Palace and Jantar Mantar. Shop for handicrafts, ride an elephant, and savour authentic Rajasthani thali.', 1),

    ('Kerala Backwaters', 'kerala', 'Nature', 'Alleppey, Kerala', 25000, '5 Days / 4 Nights', 4.9, 'kerala.jpg',
     'Cruise emerald backwaters on a traditional houseboat through God''s Own Country.',
     'Glide through palm-fringed canals on a private houseboat, watch village life drift by, and unwind with Ayurvedic spa treatments. Kerala''s backwaters offer serene lakes, lush paddy fields and fresh coastal cuisine.', 1),

    ('Ladakh', 'ladakh', 'Adventure', 'Leh, Ladakh', 35000, '7 Days / 6 Nights', 4.8, 'ladakh.jpg',
     'High-altitude deserts, turquoise lakes and the ride of a lifetime.',
     'Ladakh is a rugged land of dramatic landscapes, ancient monasteries and the stunning Pangong Lake. Perfect for bikers and trekkers, it delivers thin mountain air, prayer flags and endless Himalayan vistas.', 1),

    ('Varanasi', 'varanasi', 'Heritage', 'Uttar Pradesh', 14000, '3 Days / 2 Nights', 4.7, 'varanasi.jpg',
     'India''s spiritual heart on the sacred banks of the Ganges.',
     'One of the world''s oldest living cities, Varanasi enchants with its riverside ghats, dawn boat rides and the mesmerising evening Ganga Aarti. A deeply spiritual and cultural experience.', 0),

    ('Udaipur', 'udaipur', 'Heritage', 'Rajasthan', 20000, '4 Days / 3 Nights', 4.8, 'udaipur.jpg',
     'The romantic City of Lakes, with palaces that float on shimmering water.',
     'Udaipur is Rajasthan''s most romantic city, famed for Lake Pichola, the City Palace, Jag Mandir and the Lake Palace hotel. Enjoy boat rides, rooftop dining and royal Rajput architecture.', 0),

    ('Rishikesh', 'rishikesh', 'Adventure', 'Uttarakhand', 17000, '4 Days / 3 Nights', 4.7, 'rishikesh.jpg',
     'Yoga capital of the world with Himalayan whitewater rafting.',
     'Set where the Ganges leaves the Himalayas, Rishikesh blends spirituality and adventure — river rafting, bungee jumping, yoga retreats, the Lakshman Jhula bridge and the famous evening aarti.', 0),

    ('Andaman Islands', 'andaman', 'Beach', 'Andaman & Nicobar', 45000, '6 Days / 5 Nights', 4.9, 'andaman.jpg',
     'Untouched white-sand beaches and world-class scuba diving.',
     'The Andaman Islands offer crystal-clear turquoise waters, coral reefs and pristine beaches like Radhanagar. Snorkel, scuba dive, and unwind on some of Asia''s most beautiful shores.', 1),

    ('Darjeeling', 'darjeeling', 'Mountain', 'West Bengal', 21000, '4 Days / 3 Nights', 4.6, 'darjeeling.jpg',
     'Rolling tea gardens and sunrise over the mighty Kanchenjunga.',
     'Famous for its tea and the UNESCO toy train, Darjeeling offers stunning Himalayan views from Tiger Hill, colonial charm, monasteries and endless emerald tea estates.', 0),

    ('Hampi', 'hampi', 'Heritage', 'Karnataka', 15000, '3 Days / 2 Nights', 4.7, 'hampi.jpg',
     'Surreal boulder landscapes and the ruins of a mighty empire.',
     'A UNESCO World Heritage Site, Hampi is the vast open-air ruin of the Vijayanagara Empire — ancient temples, royal enclosures and a dramatic landscape of giant granite boulders.', 0),

    ('Munnar', 'munnar', 'Nature', 'Kerala', 19000, '4 Days / 3 Nights', 4.8, 'munnar.jpg',
     'Misty hills carpeted with endless rolling tea plantations.',
     'Munnar is a serene hill station in Kerala''s Western Ghats, known for its sprawling tea estates, cool climate, spice gardens, waterfalls and the rare Neelakurinji blooms.', 0),

    ('Jaisalmer', 'jaisalmer', 'Adventure', 'Rajasthan', 23000, '4 Days / 3 Nights', 4.7, 'jaisalmer.jpg',
     'The Golden City — desert forts, camel safaris and starlit dunes.',
     'Rising from the Thar Desert, Jaisalmer glows golden at sunset. Explore the living fort, ornate havelis, ride camels over the Sam sand dunes and camp under a blanket of stars.', 1),

    ('Mysore', 'mysore', 'Heritage', 'Karnataka', 14000, '3 Days / 2 Nights', 4.6, 'mysore.jpg',
     'Royal palaces, silk, sandalwood and the grand Dasara festival.',
     'Mysore is the cultural capital of Karnataka, home to the dazzling illuminated Mysore Palace, Chamundi Hill, bustling markets and its world-famous silk and sandalwood.', 0);

INSERT INTO packages
    (name, slug, route, price, duration, rating, image, description, highlights, featured)
VALUES
    ('Golden Triangle Tour', 'golden-triangle', 'Delhi → Agra → Jaipur', 35000, '6 Days / 5 Nights', 4.8, 'pkg-golden-triangle.jpg',
     'India''s most iconic circuit covering the capital, the Taj Mahal and the Pink City.',
     'Taj Mahal & Agra Fort|Amber Fort & City Palace|Qutub Minar & India Gate|Luxury AC transport|4-star hotels|Daily breakfast', 1),

    ('Kerala Backwaters Bliss', 'kerala-bliss', 'Kochi → Munnar → Alleppey', 42000, '7 Days / 6 Nights', 4.9, 'pkg-kerala.jpg',
     'Tea hills, spice gardens and a private houseboat cruise through God''s Own Country.',
     'Private houseboat stay|Munnar tea plantations|Ayurvedic spa session|Kathakali cultural show|Backwater village tour|All meals on houseboat', 1),

    ('Rajasthan Royal Heritage', 'rajasthan-royal', 'Jaipur → Udaipur → Jaisalmer', 55000, '8 Days / 7 Nights', 4.8, 'pkg-rajasthan.jpg',
     'Live like royalty across the forts, lakes and golden deserts of Rajasthan.',
     'Heritage palace hotels|Lake Pichola boat ride|Sam sand dunes camel safari|Desert night camping|Amber Fort elephant ride|Cultural folk dinner', 1),

    ('Himalayan Adventure', 'himalayan-adventure', 'Manali → Leh → Ladakh', 65000, '9 Days / 8 Nights', 4.7, 'pkg-himalayan.jpg',
     'An epic high-altitude journey through the world''s most dramatic mountain passes.',
     'Manali–Leh highway drive|Pangong Lake visit|Nubra Valley & sand dunes|Monastery tours|Khardung La pass|Camp & hotel stays', 0),

    ('Goa Beach Getaway', 'goa-getaway', 'North Goa → South Goa', 28000, '5 Days / 4 Nights', 4.6, 'pkg-goa.jpg',
     'Sun, sand and nightlife across Goa''s most beautiful northern and southern beaches.',
     'Beach resort stay|Sunset river cruise|Water sports session|Old Goa church tour|Spice plantation visit|Candlelight beach dinner', 0),

    ('Spiritual North India', 'spiritual-north', 'Varanasi → Rishikesh → Haridwar', 32000, '6 Days / 5 Nights', 4.7, 'pkg-spiritual.jpg',
     'A soulful journey along the sacred Ganges through India''s holiest cities.',
     'Ganga Aarti at Varanasi|Dawn boat ride on the Ganges|Rishikesh yoga session|Haridwar Har Ki Pauri|Temple visits|River rafting option', 0);

INSERT INTO hotels
    (name, slug, city, location, price_per_night, rating, image, description, amenities)
VALUES
    ('The Oberoi Amarvilas', 'oberoi-amarvilas', 'Agra', 'Taj East Gate Road, Agra', 25000, 5.0, 'hotel-amarvilas.jpg',
     'Ultra-luxury resort where every room enjoys an uninterrupted view of the Taj Mahal.',
     'Taj Mahal view|Infinity pool|Luxury spa|Fine dining|Free Wi-Fi|Airport transfer'),

    ('Taj Lake Palace', 'taj-lake-palace', 'Udaipur', 'Lake Pichola, Udaipur', 35000, 4.9, 'hotel-lakepalace.jpg',
     'A marble palace that appears to float on Lake Pichola — pure royal romance.',
     'Lakefront palace|Rooftop dining|Heritage spa|Boat transfer|Butler service|Free Wi-Fi'),

    ('The Leela Goa', 'leela-goa', 'Goa', 'Cavelossim Beach, South Goa', 18000, 4.8, 'hotel-leela.jpg',
     'Beachfront luxury with lagoons, a golf course and world-class dining.',
     'Private beach|Lagoon pool|12-hole golf|Spa & wellness|Multiple restaurants|Kids club'),

    ('Wildflower Hall', 'wildflower-hall', 'Shimla', 'Mashobra, Shimla', 22000, 4.9, 'hotel-wildflower.jpg',
     'A grand Himalayan retreat set amid cedar forests with sweeping mountain views.',
     'Mountain views|Heated indoor pool|Cedar forest spa|Fireplace suites|Fine dining|Nature trails'),

    ('Kumarakom Lake Resort', 'kumarakom-lake', 'Kumarakom', 'Vembanad Lake, Kerala', 16000, 4.7, 'hotel-kumarakom.jpg',
     'Award-winning backwater resort with meandering pool villas and Ayurveda.',
     'Backwater villas|Meandering pool|Ayurvedic spa|Houseboat dining|Cultural shows|Free Wi-Fi'),

    ('Suryagarh', 'suryagarh', 'Jaisalmer', 'Kahala Phata, Jaisalmer', 20000, 4.8, 'hotel-suryagarh.jpg',
     'A majestic golden-stone fortress hotel on the edge of the Thar Desert.',
     'Fortress architecture|Desert excursions|Heritage spa|Rooftop dining|Pool|Cultural evenings'),

    ('The Himalayan', 'the-himalayan', 'Manali', 'Hadimba Road, Manali', 12000, 4.6, 'hotel-himalayan.jpg',
     'A whimsical castle-style hotel surrounded by apple orchards and pine forest.',
     'Castle architecture|Mountain views|Spa|Multi-cuisine restaurant|Bonfire nights|Free Wi-Fi'),

    ('Taj Bengal', 'taj-bengal', 'Kolkata', 'Alipore, Kolkata', 14000, 4.7, 'hotel-bengal.jpg',
     'Refined city luxury blending Bengali heritage with modern indulgence.',
     'City-centre location|Outdoor pool|Luxury spa|Award-winning restaurants|Business centre|Free Wi-Fi');
