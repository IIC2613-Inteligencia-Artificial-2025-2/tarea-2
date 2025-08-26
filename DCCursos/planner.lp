% ===== Hechos base (NO MODIFICAR) =====
ramo(1..23).

semestre(1..14).

% ===== Relaciones posibles (NO MODIFICAR) =====
requisito(1,6). requisito(1,7).
requisito(2,6). requisito(2,8).
requisito(3,7). requisito(3,9).
requisito(4,8). requisito(4,9).
requisito(5,10).

requisito(6,11).
requisito(7,14).
requisito(8,12).
requisito(9,13).
requisito(10,15).

requisito(11,16). requisito(12,16).
requisito(13,17). requisito(14,17).
requisito(15,18).

requisito(16, 21). requisito(17, 21).
requisito(18, 22). requisito(19, 23).

ramo_semestre(1, 1).

par(6).
impar(1).

{ramo_semestre(R, S) : ramo(R)} <= 5 :- semestre(S).

{ramo_semestre(R, S) : semestre(S)} = 1 :- ramo(R).

:- ramo_semestre(R2, S), not 1 { ramo_semestre(R1, N) : semestre(N), N < S,  semestre(N)}, R1 != R2, ramo(R1), ramo(R2), semestre(S), requisito(R1, R2).

:- ramo_semestre(R, S), S \ 2 = 1, par(R), ramo(R), semestre(S).

:- ramo_semestre(R, S), S \ 2 = 0, impar(R), ramo(R), semestre(S).

superior_semestre(S) :- ramo_semestre(_, S2), S2 > S, semestre(S).

#maximize { R : ramo_semestre(R, _) }.

% Aquí puedes definir la regla max_semestre con su minimización

% ===== Salida =====
#show ramo_semestre/2.
