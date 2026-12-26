CREATE DATABASE IF NOT EXISTS controle_fronteira_rfb
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE controle_fronteira_rfb;

-- Para códigos e nomes únicos / For unique name and code number 
CREATE TABLE countries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code CHAR(3) NOT NULL UNIQUE,
    name VARCHAR(80) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- Data de nascimento válida & nacionalidade / Nationality & valid birth date
CREATE TABLE travelers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    birth_date DATE NOT NULL,
    nationality_country_id INT NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_traveler_nationality
        FOREIGN KEY (nationality_country_id)
        REFERENCES countries(id)
        ON DELETE RESTRICT
) ENGINE=InnoDB;

CREATE TABLE documents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    traveler_id INT NOT NULL,
    document_type VARCHAR(30) NOT NULL,
    document_number VARCHAR(40) NOT NULL,
    issuing_country_id INT NOT NULL,
    issue_date DATE NOT NULL,
    expiry_date DATE NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT uq_document
        UNIQUE (issuing_country_id, document_type, document_number),

    CONSTRAINT chk_document_dates
        CHECK (expiry_date > issue_date),

    CONSTRAINT fk_document_traveler
        FOREIGN KEY (traveler_id)
        REFERENCES travelers(id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_document_country
        FOREIGN KEY (issuing_country_id)
        REFERENCES countries(id)
        ON DELETE RESTRICT
    
    INDEX idx_documents_traveler (traveler_id),
    INDEX idx_documents_expiry (expiry_date)
) ENGINE=InnoDB;

CREATE TABLE agents (
  id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  display_name VARCHAR(100) NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS inspections (
  id BIGINT AUTO_INCREMENT PRIMARY KEY,
  traveler_id INT NOT NULL,
  agent_id INT NOT NULL,
  decision VARCHAR(10) NOT NULL,
  reason VARCHAR(500) NOT NULL,
  inspected_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  
  CONSTRAINT chk_inspections_decision
    CHECK (decision IN ('approved', 'denied', 'review')),
  
  CONSTRAINT fk_inspections_traveler FOREIGN KEY (traveler_id)
    REFERENCES travelers(id) ON UPDATE RESTRICT ON DELETE RESTRICT,
  
  CONSTRAINT fk_inspections_agent FOREIGN KEY (agent_id)
    REFERENCES agents(id) ON UPDATE RESTRICT ON DELETE RESTRICT,
  
  INDEX idx_inspections_traveler_date (traveler_id, inspected_at),
  INDEX idx_inspections_agent_date (agent_id, inspected_at),
  INDEX idx_inspections_decision_date (decision, inspected_at)
) ENGINE=InnoDB;