-- Los roles son del servidor entero, no de una base.
CREATE ROLE orq_duenio NOLOGIN;
CREATE ROLE orq_app LOGIN PASSWORD 'solo-para-practicar';
CREATE ROLE orq_lectura LOGIN;
CREATE ROLE orq_visita LOGIN;
