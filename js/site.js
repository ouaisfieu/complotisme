/* Observatoire du complotisme — interactions */

// --- nav actif
(function(){
  var p = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('nav.nav a').forEach(function(a){
    if(a.getAttribute('href') === p) a.classList.add('active');
  });
})();

// --- filtre chronologique
(function(){
  var btns = document.querySelectorAll('.era-bar button');
  if(!btns.length) return;
  var evs = document.querySelectorAll('.ev');
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      btns.forEach(function(x){x.classList.remove('active')});
      b.classList.add('active');
      var e = b.dataset.era;
      evs.forEach(function(ev){
        ev.classList.toggle('hide', !(e === 'all' || ev.dataset.era === e));
      });
    });
  });
})();

// --- barres animées à l'apparition
(function(){
  var fills = document.querySelectorAll('.bar-fill');
  if(!fills.length) return;
  if(!('IntersectionObserver' in window)){
    fills.forEach(function(f){ f.style.width = f.dataset.v + '%'; });
    return;
  }
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){
        en.target.style.width = en.target.dataset.v + '%';
        io.unobserve(en.target);
      }
    });
  }, {threshold:.25});
  fills.forEach(function(f){ io.observe(f); });
})();

// --- quiz de classification
(function(){
  var root = document.getElementById('quiz');
  if(!root) return;

  var LABELS = ['Complot réel', 'Théorie du complot', 'Panique persécutrice'];

  var Q = [
    {q:"En 63 av. J.-C., le sénateur ruiné Catilina prépare secrètement l'élimination d'une partie de l'élite romaine. Cicéron le dénonce au Sénat ; les conjurés sont jugés puis exécutés.",
     a:0, e:"Objectif limité, acteurs identifiés, révélation par un mécanisme institutionnel, échec partiel : tous les marqueurs du complot réel. Salluste et les Catilinaires nous le transmettent comme un fait, pas comme une hypothèse."},
    {q:"En 1321, une rumeur accuse les lépreux — soudoyés par les juifs, eux-mêmes payés par le roi de Grenade — d'empoisonner les puits du sud-ouest de la France. À Chinon, 160 juifs sont brûlés vifs.",
     a:2, e:"Aucune enquête, aucune preuve, un bouc émissaire désigné à une foule angoissée : c'est le schéma persécutoire. Robert Höniger avait déjà montré en 1882 que les massacres précédaient souvent l'arrivée de la peste — la logique était persécutrice avant d'être sanitaire."},
    {q:"Le programme COINTELPRO du FBI (1956-1971) surveille, infiltre, diffame et détruit des organisations jugées subversives, du mouvement des droits civiques au Black Panther Party, jusqu'à l'assassinat ciblé de Fred Hampton.",
     a:0, e:"Complot d'État réel, révélé par le vol de documents dans une agence du FBI en 1971. Il rappelle que la défiance civique n'est pas toujours un délire — et c'est précisément pour cela qu'il alimente ensuite tous les récits complotistes."},
    {q:"Les Protocoles des Sages de Sion présentent le procès-verbal d'un plan juif de conquête du monde. Le plagiat d'un pamphlet de Maurice Joly est démontré dès 1921 ; le procès de Berne confirme le faux en 1935.",
     a:1, e:"Un faux fabriqué par l'Okhrana, réfuté deux fois de façon décisive, et pourtant l'un des livres les plus lus de l'entre-deux-guerres. L'imperméabilité à la réfutation est la signature de la théorie du complot."},
    {q:"Les procès de Moscou (1936-1938) accusent d'anciens dirigeants bolcheviks d'avoir formé une « organisation militaire trotskiste antisoviétique ». Les aveux sont extorqués ; la seule opération n°00447 condamne plus de 767 000 personnes.",
     a:2, e:"Un pouvoir fabrique le complot dont il a besoin pour éliminer ses rivaux. Le complot est ici l'instrument de la persécution, pas son objet."},
    {q:"À partir de 1953, la CIA mène le programme MK-Ultra : expériences de manipulation mentale sur des sujets souvent non consentants, longtemps dissimulées puis partiellement révélées par des commissions d'enquête.",
     a:0, e:"Complot réel et documenté. Kathryn Olmsted note toutefois qu'aucun complot gouvernemental avéré n'a jamais eu pour but premier de tuer ou rendre malades des populations entières — la différence d'échelle avec le complot fantasmé reste massive."},
    {q:"QAnon affirme depuis 2017 qu'une cabale d'élites satanistes et pédocriminelles contrôle le monde et que Donald Trump mène contre elle une guerre secrète. Environ 5 000 « Q drops » ont été publiés ; aucune prédiction ne s'est réalisée.",
     a:1, e:"Accusation grave, jamais prouvée, se soustrayant à l'administration de la preuve, moins plausible que les explications concurrentes : les trois critères cumulatifs de Reichstadt sont réunis. Les conséquences, elles, sont bien réelles — 6 janvier 2021."},
    {q:"L'opération « Doppelganger », révélée en 2022 par EU DisinfoLab, clone des sites de médias occidentaux authentiques pour y publier de faux articles. L'UE sanctionne deux entités russes ; la justice américaine saisit 32 noms de domaine en 2024.",
     a:0, e:"Complot réel — et l'État en est l'auteur, non la victime. C'est le rappel que les opérations d'influence documentées existent, ce qui rend d'autant plus nécessaire de savoir les distinguer des récits fantasmés."}
  ];

  var i = 0, score = 0;

  function draw(){
    if(i >= Q.length){
      var msg = score === Q.length
        ? "Sans faute. La grille de lecture est acquise."
        : (score >= Q.length - 2
          ? "Solide. Les cas litigieux sont précisément ceux où la confusion est rentable."
          : "Le tri est plus difficile qu'il n'y paraît — et c'est exactement le ressort du complotisme.");
      root.innerHTML =
        '<div class="quiz-meta"><span>Épreuve terminée</span><span>' + score + ' / ' + Q.length + '</span></div>' +
        '<div class="quiz-q">' + msg + '</div>' +
        '<p>Confondre les trois catégories est le principal levier rhétorique du complotisme : « le Watergate était vrai, donc… ». La réponse n\'est pas de nier les complots réels, mais de maintenir pour chacun l\'exigence de preuve qui a permis de les établir.</p>' +
        '<button class="btn" id="qr">Recommencer</button>';
      document.getElementById('qr').addEventListener('click', function(){ i=0; score=0; draw(); });
      return;
    }
    var it = Q[i];
    root.innerHTML =
      '<div class="quiz-meta"><span>Cas ' + (i+1) + ' sur ' + Q.length + '</span><span>Score ' + score + '</span></div>' +
      '<div class="quiz-q">' + it.q + '</div>' +
      '<div class="quiz-opts">' + LABELS.map(function(l,ix){
        return '<button data-i="' + ix + '">' + l + '</button>';
      }).join('') + '</div>' +
      '<div id="qfb"></div>';

    root.querySelectorAll('.quiz-opts button').forEach(function(b){
      b.addEventListener('click', function(){
        var pick = +b.dataset.i, ok = pick === it.a;
        if(ok) score++;
        root.querySelectorAll('.quiz-opts button').forEach(function(x){
          x.disabled = true;
          if(+x.dataset.i === it.a) x.classList.add('right');
          else if(+x.dataset.i === pick) x.classList.add('wrong');
        });
        document.getElementById('qfb').innerHTML =
          '<div class="quiz-fb' + (ok ? '' : ' no') + '"><b>' + (ok ? 'Classement exact' : 'Classement erroné — ' + LABELS[it.a]) + '</b>' + it.e + '</div>' +
          '<button class="btn" id="qn">' + (i+1 < Q.length ? 'Cas suivant' : 'Voir le résultat') + '</button>';
        document.getElementById('qn').addEventListener('click', function(){ i++; draw(); });
      });
    });
  }
  draw();
})();

// --- année
document.querySelectorAll('.js-year').forEach(function(e){ e.textContent = new Date().getFullYear(); });
