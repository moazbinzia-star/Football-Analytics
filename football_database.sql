BEGIN TRANSACTION;
CREATE TABLE "benchmarks" (
"metric" TEXT,
  "ideal_min" REAL,
  "ideal_max" REAL
);
INSERT INTO "benchmarks" VALUES('wins',15.0,38.0);
INSERT INTO "benchmarks" VALUES('goals_scored',50.0,100.0);
INSERT INTO "benchmarks" VALUES('goals_conceded',0.0,30.0);
INSERT INTO "benchmarks" VALUES('points',60.0,100.0);
INSERT INTO "benchmarks" VALUES('win_rate',50.0,100.0);
INSERT INTO "benchmarks" VALUES('draw_rate',0.0,30.0);
INSERT INTO "benchmarks" VALUES('loss_rate',0.0,20.0);
INSERT INTO "benchmarks" VALUES('goals_per_game',1.5,3.5);
INSERT INTO "benchmarks" VALUES('clean_sheets',10.0,25.0);
INSERT INTO "benchmarks" VALUES('goal_difference',20.0,70.0);
CREATE TABLE "notes" (
"source" TEXT,
  "content" TEXT
);
INSERT INTO "notes" VALUES('league_notes.pdf','Football League Analysis Project - League Notes
Premier League, England:
The Premier League is the top football league in England and one of the
most watched leagues in the world. It consists of 20 teams playing 38
matches each season. Known for its competitive nature and high intensity
matches. Manchester City have dominated recently winning multiple titles.
La Liga, Spain:
La Liga is the top professional football division in Spain. Real Madrid
and Barcelona are the most successful clubs historically. The league is
known for its technical and tactical style of play. Real Madrid are the
most successful Champions League club in history.
Serie A, Italy:
Serie A is the top football league in Italy. Known for its tactical and
defensive style of play. Inter Milan and Juventus are among the most
successful clubs. Napoli recently won their first title in 33 years
under manager Luciano Spalletti.
Bundesliga, Germany:
The Bundesliga is the top football league in Germany. Bayern Munich have
dominated the league winning consecutive titles. Known for its high
scoring matches and passionate fan culture. Borussia Dortmund are
Bayern''s biggest rivals.
Ligue 1, France:
Ligue 1 is the top football league in France. PSG have dominated
recently with their wealthy ownership. Known for producing world classtalent like Kylian Mbappe. Marseille are the only French club to have
won the Champions League.');
CREATE TABLE "stats" (
"team" TEXT,
  "league" TEXT,
  "position" INTEGER,
  "played" INTEGER,
  "wins" INTEGER,
  "draws" INTEGER,
  "losses" INTEGER,
  "goals_scored" INTEGER,
  "goals_conceded" INTEGER,
  "goal_difference" INTEGER,
  "points" INTEGER,
  "win_rate" REAL,
  "loss_rate" REAL,
  "draw_rate" REAL,
  "goals_per_game" REAL
);
INSERT INTO "stats" VALUES('Arsenal FC','Premier League',1,32,21,7,4,62,24,38,70,65.62,12.5,21.88,1.94);
INSERT INTO "stats" VALUES('Manchester City FC','Premier League',2,31,19,7,5,63,28,35,64,61.29,16.13,22.58,2.03);
INSERT INTO "stats" VALUES('Manchester United FC','Premier League',3,32,15,10,7,57,45,12,55,46.88,21.88,31.25,1.78);
INSERT INTO "stats" VALUES('Aston Villa FC','Premier League',4,32,16,7,9,43,38,5,55,50.0,28.12,21.88,1.34);
INSERT INTO "stats" VALUES('Liverpool FC','Premier League',5,32,15,7,10,52,42,10,52,46.88,31.25,21.88,1.62);
INSERT INTO "stats" VALUES('FC Barcelona','La Liga',1,31,26,1,4,84,30,54,79,83.87,12.9,3.23,2.71);
INSERT INTO "stats" VALUES('Real Madrid CF','La Liga',2,31,22,4,5,65,29,36,70,70.97,16.13,12.9,2.1);
INSERT INTO "stats" VALUES('Villarreal CF','La Liga',3,31,19,4,8,56,36,20,61,61.29,25.81,12.9,1.81);
INSERT INTO "stats" VALUES('Club Atlético de Madrid','La Liga',4,31,17,6,8,51,32,19,57,54.84,25.81,19.35,1.65);
INSERT INTO "stats" VALUES('Real Betis Balompié','La Liga',5,31,11,13,7,45,38,7,46,35.48,22.58,41.94,1.45);
INSERT INTO "stats" VALUES('FC Internazionale Milano','Serie A',1,33,25,3,5,78,29,49,78,75.76,15.15,9.09,2.36);
INSERT INTO "stats" VALUES('SSC Napoli','Serie A',2,33,20,6,7,48,33,15,66,60.61,21.21,18.18,1.45);
INSERT INTO "stats" VALUES('AC Milan','Serie A',3,32,18,9,5,47,27,20,63,56.25,15.62,28.12,1.47);
INSERT INTO "stats" VALUES('Juventus FC','Serie A',4,32,17,9,6,55,29,26,60,53.12,18.75,28.12,1.72);
INSERT INTO "stats" VALUES('Como 1907','Serie A',5,33,16,10,7,57,28,29,58,48.48,21.21,30.3,1.73);
INSERT INTO "stats" VALUES('FC Bayern München','Bundesliga',1,29,24,4,1,105,27,78,76,82.76,3.45,13.79,3.62);
INSERT INTO "stats" VALUES('Borussia Dortmund','Bundesliga',2,30,19,7,4,61,31,30,64,63.33,13.33,23.33,2.03);
INSERT INTO "stats" VALUES('RB Leipzig','Bundesliga',3,30,18,5,7,58,37,21,59,60.0,23.33,16.67,1.93);
INSERT INTO "stats" VALUES('VfB Stuttgart','Bundesliga',4,29,17,5,7,60,38,22,56,58.62,24.14,17.24,2.07);
INSERT INTO "stats" VALUES('TSG 1899 Hoffenheim','Bundesliga',5,30,16,6,8,59,44,15,54,53.33,26.67,20.0,1.97);
INSERT INTO "stats" VALUES('Paris Saint-Germain FC','Ligue 1',1,27,20,3,4,61,23,38,63,74.07,14.81,11.11,2.26);
INSERT INTO "stats" VALUES('Racing Club de Lens','Ligue 1',2,29,20,2,7,57,29,28,62,68.97,24.14,6.9,1.97);
INSERT INTO "stats" VALUES('Lille OSC','Ligue 1',3,29,16,5,8,49,34,15,53,55.17,27.59,17.24,1.69);
INSERT INTO "stats" VALUES('Olympique de Marseille','Ligue 1',4,30,16,4,10,58,40,18,52,53.33,33.33,13.33,1.93);
INSERT INTO "stats" VALUES('Olympique Lyonnais','Ligue 1',5,29,15,6,8,43,29,14,51,51.72,27.59,20.69,1.48);
CREATE TABLE "teams" (
"Team" TEXT,
  "League" TEXT,
  "Country" TEXT,
  "Founded" INTEGER,
  "Stadium" TEXT,
  "Capacity" INTEGER,
  "Manager" TEXT
);
INSERT INTO "teams" VALUES('Manchester City','Premier League','England',1880,'Etihad Stadium',53400,'Pep Guardiola');
INSERT INTO "teams" VALUES('Arsenal','Premier League','England',1886,'Emirates Stadium',60704,'Mikel Arteta');
INSERT INTO "teams" VALUES('Liverpool','Premier League','England',1892,'Anfield',53394,'Arne Slot');
INSERT INTO "teams" VALUES('Chelsea','Premier League','England',1905,'Stamford Bridge',40341,'Enzo Maresca');
INSERT INTO "teams" VALUES('Manchester United','Premier League','England',1878,'Old Trafford',74310,'Ruben Amorim');
INSERT INTO "teams" VALUES('Real Madrid','La Liga','Spain',1902,'Santiago Bernabeu',81044,'Carlo Ancelotti');
INSERT INTO "teams" VALUES('Barcelona','La Liga','Spain',1899,'Olimpic Lluis Companys',54367,'Hansi Flick');
INSERT INTO "teams" VALUES('Atletico Madrid','La Liga','Spain',1903,'Metropolitano',68456,'Diego Simeone');
INSERT INTO "teams" VALUES('Sevilla','La Liga','Spain',1890,'Ramon Sanchez Pizjuan',43883,'Francisco');
INSERT INTO "teams" VALUES('Valencia','La Liga','Spain',1919,'Mestalla',49430,'Carlos Corberan');
INSERT INTO "teams" VALUES('Juventus','Serie A','Italy',1897,'Allianz Stadium',41507,'Thiago Motta');
INSERT INTO "teams" VALUES('AC Milan','Serie A','Italy',1899,'San Siro',75923,'Paulo Fonseca');
INSERT INTO "teams" VALUES('Inter Milan','Serie A','Italy',1908,'San Siro',75923,'Simone Inzaghi');
INSERT INTO "teams" VALUES('Napoli','Serie A','Italy',1926,'Diego Armando Maradona',54726,'Antonio Conte');
INSERT INTO "teams" VALUES('Roma','Serie A','Italy',1927,'Olimpico',70634,'Claudio Ranieri');
INSERT INTO "teams" VALUES('Bayern Munich','Bundesliga','Germany',1900,'Allianz Arena',75024,'Vincent Kompany');
INSERT INTO "teams" VALUES('Borussia Dortmund','Bundesliga','Germany',1909,'Signal Iduna Park',81365,'Niko Kovac');
INSERT INTO "teams" VALUES('RB Leipzig','Bundesliga','Germany',2009,'Red Bull Arena',47069,'Marco Rose');
INSERT INTO "teams" VALUES('Bayer Leverkusen','Bundesliga','Germany',1904,'BayArena',30210,'Xabi Alonso');
INSERT INTO "teams" VALUES('Eintracht Frankfurt','Bundesliga','Germany',1899,'Deutsche Bank Park',51500,'Dino Toppmoller');
INSERT INTO "teams" VALUES('PSG','Ligue 1','France',1970,'Parc des Princes',47929,'Luis Enrique');
INSERT INTO "teams" VALUES('Marseille','Ligue 1','France',1899,'Orange Velodrome',67394,'Roberto De Zerbi');
INSERT INTO "teams" VALUES('Lyon','Ligue 1','France',1950,'Groupama Stadium',59186,'Pierre Sage');
INSERT INTO "teams" VALUES('Monaco','Ligue 1','France',1924,'Stade Louis II',18523,'Adi Hutter');
INSERT INTO "teams" VALUES('Lille','Ligue 1','France',1944,'Stade Pierre Mauroy',50186,'Bruno Genesio');
COMMIT;
