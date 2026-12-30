# Planetas com estrela escondida (30/12/2026)

Pergunta: quais planetas em trânsito têm uma estrela companheira que o catálogo ignora, e por isso são maiores do que se diz?

- 3.641 estrelas com planeta em trânsito achadas no Gaia DR4; 123 "sozinhas" no arquivo da NASA (sy_snum=1) têm par ligado no DR4.
- Das 83 com nome Kepler, 68 já estavam no Furlan 2017 na mesma distância (0,12"). Kepler-565, 1964 e 1676 estão no Robo-AO IV (arXiv 1712.04454), já com raio corrigido. KOI-984 já conhecida e com diluição tratada (arXiv 2111.09668).
- Cinco planetas cruzariam 1,7 raio (Kepler-1281, 1795, 1006, 1433, 1079 b): todas as companheiras já estavam no Furlan.
- A diferença de brilho do Gaia (dG) NÃO serve para pares colados: abaixo de ~0,5" erra até 2,5 mag (Kepler-336: 0,17 no Gaia, 2,7 na foto; Kepler-746: 0,17 e 2,3). De 0,8 a 1,2" o erro típico é 0,04 com espalhamento 0,37. Fatores de raio de r_novo abaixo de 0,8" devem ser ignorados.
- NGTS-31 (0,30"): foto do SOAR de 2021 não viu companheira e o artigo não corrigiu diluição. O brilho do Gaia não é confiável nessa distância, então o efeito é desconhecido.
- Não conferido na literatura: as demais companheiras fora do Kepler (TOI, K2, WASP, CoRoT...) e se o erro de brilho já foi publicado (ver arXiv 2612.17811).

Scripts: cruza.py (pares), calibra.py (Gaia contra fotos; gera sobra.csv).

Atualização: o erro de brilho em pares colados já é conhecido pela própria equipe (arXiv 2612.03650, 2612.05719: trânsitos misturados). Não é achado novo.

## Fora do Kepler (30/12, 40 estrelas, exo.py)
- NGTS-31 / TOI-2721: companheira CONFIRMADA. ExoFOP: SOAR 10/2021 0,3124" PA 314,5 dI=2,2; Gemini 03/2024 0,305" d832=2,33 e 0,312" d562=3,16. Gaia DR4: 0,3035", PA 314,4 (o brilho do Gaia, 0,10, está errado). O artigo (Vines et al., stae2616, seção 2.5) usa a imagem SOAR e diz que não há companheira; diluição fixada em 1. Raio 1,61 -> ~1,71 RJ (+6%) se o planeta orbita a principal; está dentro do erro publicado (0,16). Falta: refazer o raio da estrela sem a luz da outra. Busca rápida não achou correção publicada.
- Demais: 37 mudam menos de 8%, TOI-907.01 (+17%) e TOI-5319 b (+12%) já têm a companheira no ExoFOP; não conferi se os artigos corrigiram.
- WASP-155: Gaia dG 2,57, Gemini 5,3 a 5,5 na mesma distância. Discrepância não explicada.
- Sem companheira no ExoFOP não prova que seja nova (WTS-2, Qatar-3, CoRoT-14, HATS-56, K2-238 não conferidos nos artigos).

## Ideias propostas em 30/12 (aguardando escolha)
1. Planetas publicados x fotos públicas no ExoFOP (casos como NGTS-31). 2. Variáveis do Gaia DR4 dentro das manchas Fermi sem dono (pulsares "aranha"). 3. NUBASE inteiro, não só alfa. 4. Taxa de apagões. 5. NIST: tempos de vida x probabilidades de transição (novidade não checada).
Descartadas por já feitas: buracos negros/estrelas de nêutrons por órbita (2612.15890, 2612.04279), distâncias de pulsares (2612.31509), alfa em núcleos estáveis (PLB 2026), limpeza do SuperCon.
