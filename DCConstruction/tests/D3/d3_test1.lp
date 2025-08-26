#const maxz = 2.
ancho(5). alto(5).

% objetivo simple para probar las capas
objetivo(1..3, 0, azul).
objetivo(1..3, 2, amarillo).
objetivo(1, 1, verde).
objetivo(2, 1, rojo).
objetivo(0, 1, rojo).

% inventario
cupo(lineal2h, 3).
cupo(lineal2v, 3).
cupo(lineal3h, 3).
cupo(lineal3v, 2).
cupo(lineal4h, 0).
cupo(lineal4v, 0).
cupo(cuadrado2x2, 1).
cupo(l2x3norte1, 1).
cupo(l2x3norte2, 0).
cupo(l2x3este1, 0).
cupo(l2x3este2, 0).
cupo(l2x3sur1, 0).
cupo(l2x3sur2, 0).
cupo(l2x3oeste1, 0).
cupo(l2x3oeste2, 0).
