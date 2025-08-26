#const maxz = 2.
ancho(6). alto(6).

% objetivo: Un círculo con anillos concéntricos, deben estar conectados
% ---- Borde azul externo (espesor 1) ----
objetivo(0..5,0,azul).
objetivo(0..5,5,azul).
objetivo(0,1..4,azul).
objetivo(5,1..4,azul).
% ---- Anillo rojo interno (marco 4x4 en 1..4) ----
objetivo(1..4,1,rojo).
objetivo(1..4,4,rojo).
objetivo(1,1..4,rojo).
objetivo(4,1..4,rojo).
% ---- Centro 2x2 amarillo ----
objetivo(2..3,2..3,amarillo).

% inventario
cupo(lineal2h, 6).
cupo(lineal2v, 6).
cupo(lineal3h, 6).
cupo(lineal3v, 6).
cupo(lineal4h, 3).
cupo(lineal4v, 3).
cupo(cuadrado2x2, 2).
cupo(l2x3norte1, 2).
cupo(l2x3norte2, 2).
cupo(l2x3este1, 2).
cupo(l2x3este2, 2).
cupo(l2x3sur1, 2).
cupo(l2x3sur2, 2).
cupo(l2x3oeste1, 2).
cupo(l2x3oeste2, 2).
