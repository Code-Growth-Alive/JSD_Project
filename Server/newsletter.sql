CREATE DATABASE newsletter;
USE newsletter;

CREATE TABLE abonnes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE
) ENGINE=InnoDB;

CREATE TABLE news (
    id_news INT AUTO_INCREMENT PRIMARY KEY,
    titre VARCHAR(255) NOT NULL,
    contenu TEXT NOT NULL,
    document VARCHAR(255),
    date_heure DATETIME DEFAULT CURRENT_TIMESTAMP,
    statut ENUM('brouillon', 'publie') DEFAULT 'brouillon'
) ENGINE=InnoDB;

CREATE TABLE archive (
    id_archive INT AUTO_INCREMENT PRIMARY KEY,
    id_news INT NOT NULL,
    date_archive DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_news) REFERENCES news(id_news) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE envois (
    id_envoi INT AUTO_INCREMENT PRIMARY KEY,
    id_abonne INT NOT NULL,
    id_news INT NOT NULL,
    date_envoi DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_abonne) REFERENCES abonnes(id) ON DELETE CASCADE,
    FOREIGN KEY (id_news) REFERENCES news(id_news) ON DELETE CASCADE
) ENGINE=InnoDB;
