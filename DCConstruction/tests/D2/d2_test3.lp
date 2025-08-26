#const maxz = 0.
ancho(5). alto(5).

% objetivo: cuadrantes de 2x2 con distintos colores separadas
objetivo(0..1,0..1,azul).
objetivo(3..4,0..1,rojo).
objetivo(0..1,3..4,verde).
objetivo(3..4,3..4,amarillo).

% inventario
cupo(lineal2h, 10).
cupo(lineal2v, 10).
cupo(lineal3h, 0).
cupo(lineal3v, 0).
cupo(lineal4h, 0).
cupo(lineal4v, 0).
cupo(cuadrado2x2, 4).
cupo(l2x3norte1, 0).
cupo(l2x3norte2, 0).
cupo(l2x3este1, 0).
cupo(l2x3este2, 0).
cupo(l2x3sur1, 0).
cupo(l2x3sur2, 0).
cupo(l2x3oeste1, 0).
cupo(l2x3oeste2, 0).
