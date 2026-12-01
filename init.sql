CREATE TABLE IF NOT EXISTS items (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(120) NOT NULL,
  location VARCHAR(120) NOT NULL,
  status ENUM('Lost','Found') NOT NULL,
  contact VARCHAR(80) NOT NULL,
  resolved TINYINT(1) DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO items (title,location,status,contact) VALUES
 ('Blue water bottle','Library, 2nd floor','Found','Front desk'),
 ('Black scientific calculator','Lab 3','Lost','sahil@example.com');
