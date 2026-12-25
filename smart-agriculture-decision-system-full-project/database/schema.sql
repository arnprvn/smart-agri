CREATE DATABASE IF NOT EXISTS smart_agriculture
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE smart_agriculture;

CREATE TABLE IF NOT EXISTS farmers (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150) UNIQUE,
  location VARCHAR(150),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS soil_analysis (
  id INT AUTO_INCREMENT PRIMARY KEY,
  farmer_id INT NULL,
  nitrogen FLOAT NOT NULL,
  phosphorus FLOAT NOT NULL,
  potassium FLOAT NOT NULL,
  ph FLOAT NOT NULL,
  moisture FLOAT NULL,
  summary JSON NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (farmer_id) REFERENCES farmers(id)
);

CREATE TABLE IF NOT EXISTS crop_predictions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  farmer_id INT NULL,
  input_data JSON NOT NULL,
  recommended_crop VARCHAR(100) NOT NULL,
  confidence FLOAT NULL,
  model_version VARCHAR(50),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (farmer_id) REFERENCES farmers(id)
);

CREATE TABLE IF NOT EXISTS weather_records (
  id INT AUTO_INCREMENT PRIMARY KEY,
  location VARCHAR(150) NOT NULL,
  temperature_c FLOAT,
  humidity FLOAT,
  rainfall_mm FLOAT,
  observed_at DATETIME,
  provider VARCHAR(100),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS fertilizer_recommendations (
  id INT AUTO_INCREMENT PRIMARY KEY,
  farmer_id INT NULL,
  crop VARCHAR(100) NOT NULL,
  soil_summary JSON,
  recommendation TEXT NOT NULL,
  disclaimer TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (farmer_id) REFERENCES farmers(id)
);

CREATE TABLE IF NOT EXISTS disease_detections (
  id INT AUTO_INCREMENT PRIMARY KEY,
  farmer_id INT NULL,
  image_path VARCHAR(500) NOT NULL,
  predicted_disease VARCHAR(150),
  confidence FLOAT,
  model_version VARCHAR(50),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (farmer_id) REFERENCES farmers(id)
);

CREATE TABLE IF NOT EXISTS market_prices (
  id INT AUTO_INCREMENT PRIMARY KEY,
  crop VARCHAR(100) NOT NULL,
  market VARCHAR(150),
  price_per_quintal DECIMAL(10,2) NOT NULL,
  price_date DATE NOT NULL,
  source VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
