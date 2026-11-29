SET NAMES utf8mb4;
USE meu_banco;
CREATE TABLE IF NOT EXISTS alunos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    curso VARCHAR(100) NOT NULL
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Dados ficticios. Inicializacao executada somente no volume novo.
INSERT INTO alunos (nome, curso) VALUES
    ('Ana Silva', 'Técnico em Informática'),
    ('Bruno Santos', 'Técnico em Informática'),
    ('Carla Oliveira', 'Redes de Computadores');
