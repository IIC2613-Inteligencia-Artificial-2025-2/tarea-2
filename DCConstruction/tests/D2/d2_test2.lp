#const maxz = 0.
ancho(6). alto(6).

% objetivo: cuadrado 4x4 con diferentes colores
objetivo(2..3,2..3,amarillo).
objetivo(1..4,1, azul).
objetivo(1,2,azul). objetivo(4,2,azul).
objetivo(1,3,rojo). objetivo(4,3,rojo).
objetivo(1..4,4, rojo).

% inventario
cupo(lineal2h, 3).
cupo(lineal2v, 3).
cupo(lineal3h, 3).
cupo(lineal3v, 3).
cupo(lineal4h, 3).
cupo(lineal4v, 3).
cupo(cuadrado2x2, 1).
cupo(l2x3norte1, 1).
cupo(l2x3norte2, 1).
cupo(l2x3este1, 1).
cupo(l2x3este2, 1).
cupo(l2x3sur1, 1).
cupo(l2x3sur2, 1).
cupo(l2x3oeste1, 1).
cupo(l2x3oeste2, 1).