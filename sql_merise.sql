-- ----------------------------------------------------------
-- Script MYSQL pour mcd 
-- ----------------------------------------------------------


-- ----------------------------
-- Table: _compte_d_origine
-- ----------------------------
CREATE TABLE _compte_d_origine (
  id INT NOT NULL,
  nom_d_origine VARCHAR(50) NOT NULL,
  CONSTRAINT _compte_d_origine_PK PRIMARY KEY (id)
)ENGINE=InnoDB;


-- ----------------------------
-- Table: _Transaction
-- ----------------------------
CREATE TABLE _Transaction (
  id INT NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  isFraud TINYINT(1) NOT NULL,
  old_balance_org DECIMAL(10,2) NOT NULL,
  new_balance_org DECIMAL(10,2) NOT NULL,
  old_balance_dest DECIMAL(10,2) NOT NULL,
  new_balance_dest DECIMAL(10,2) NOT NULL,
  type TEXT NOT NULL,
  CONSTRAINT _Transaction_PK PRIMARY KEY (id)
)ENGINE=InnoDB;


-- ----------------------------
-- Table: _Compte_receveur
-- ----------------------------
CREATE TABLE _Compte_receveur (
  id INT NOT NULL,
  name_dest VARCHAR(50) NOT NULL,
  CONSTRAINT _Compte_receveur_PK PRIMARY KEY (id)
)ENGINE=InnoDB;


-- ----------------------------
-- Table: _faire
-- ----------------------------
CREATE TABLE _faire (
  id INT NOT NULL,
  id__compte_d_origine INT NOT NULL,
  CONSTRAINT _faire_PK PRIMARY KEY (id, id__compte_d_origine),
  CONSTRAINT _faire_id_FK FOREIGN KEY (id) REFERENCES _Transaction (id)
)ENGINE=InnoDB;


-- ----------------------------
-- Table: recevoir
-- ----------------------------
CREATE TABLE recevoir (
  id INT NOT NULL,
  id__Transaction INT NOT NULL,
  CONSTRAINT recevoir_PK PRIMARY KEY (id, id__Transaction),
  CONSTRAINT recevoir_id__Transaction_FK FOREIGN KEY (id__Transaction) REFERENCES _Transaction (id)
)ENGINE=InnoDB;


-- ===== FOREIGN KEYS =====

ALTER TABLE _faire
  ADD CONSTRAINT _faire_id__compte_d_origine_FK FOREIGN KEY (id__compte_d_origine)
  REFERENCES _compte d'origine (id);

ALTER TABLE recevoir
  ADD CONSTRAINT recevoir_id_FK FOREIGN KEY (id)
  REFERENCES _Compte receveur (id);