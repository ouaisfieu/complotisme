# -*- coding: utf-8 -*-
from gen_layout import page

PAGES = {}

# ============================================================ ACCUEIL
PAGES["index.html"] = ("Observatoire du complotisme — dossier de synthèse",
"De Catilina à l'IA générative : un dossier documenté sur le complotisme — définitions, histoire, psychologie, complots réels, diffusion numérique, dérives scientifiques et stratégies de résilience.",
r"""
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <div class="eyebrow">Dossier de synthèse · Épistémologie du soupçon</div>
        <h1>Tout n'arrive pas<br>par accident.<br>Mais presque rien<br>n'arrive comme prévu.</h1>
        <p class="lede">Le premier axiome de la pensée conspirationniste est la négation du hasard. Ce dossier ne cherche pas à ridiculiser le doute — il cherche à rendre au doute sa méthode : ce qui sépare une hypothèse de complot réfutable d'un système de croyance qui a organisé sa propre invulnérabilité.</p>
      </div>
      <div class="hero-figure">
        <p><strong>Trois régimes, jamais un seul.</strong> Le levier rhétorique central du complotisme consiste à les confondre. Ce dossier les sépare systématiquement.</p>
        <div class="chips">
          <span class="chip c-doc">Complot réel</span>
          <span class="chip c-fab">Théorie du complot</span>
          <span class="chip c-per">Panique persécutrice</span>
        </div>
        <p>Le complot réel a un objectif limité, échoue souvent partiellement et finit par être révélé par la presse, la justice ou une commission d'enquête. La théorie du complot postule un pouvoir quasi omniscient, jamais démasqué, et réinterprète toute preuve contraire comme une manœuvre supplémentaire.</p>
      </div>
    </div>
    <div class="hero-index">
      <span>12 sections</span>
      <span>2 088 ans couverts</span>
      <span>Sources académiques &amp; institutionnelles</span>
      <span>Test de classification interactif</span>
    </div>
  </div>
</section>

<section class="figs" aria-label="Repères chiffrés">
  <div class="fig"><div class="n">79<small> %</small></div><div class="l">des Français adhèrent à au moins une théorie du complot ; 13 % à au moins sept.</div><span class="s">Ifop / Fondation Jean-Jaurès / Conspiracy Watch, janv. 2018 — n=1 252</span></div>
  <div class="fig"><div class="n">70<small> %</small></div><div class="l">de probabilité de repartage en plus pour une fausse nouvelle que pour une information vraie.</div><span class="s">Vosoughi, Roy &amp; Aral, <em>Science</em>, 2018 — 126 000 cascades</span></div>
  <div class="fig"><div class="n">330 000</div><div class="l">morts évitables estimées en Afrique du Sud après l'adoption d'une thèse négationniste par le pouvoir.</div><span class="s">Chigwedere et al., Harvard — 2000-2005</span></div>
  <div class="fig"><div class="n">3<small> %</small></div><div class="l">seulement des cas OVNI restent inexpliqués après enquête méthodique du GEIPAN.</div><span class="s">GEIPAN / CNES — catégorie D</span></div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div class="eyebrow">Sommaire</div>
      <h2>Onze entrées dans un même phénomène</h2>
      <p>Chaque section s'appuie sur des travaux nommés — Popper, Hofstadter, Boltanski, Taguieff, Barkun, Douglas, Fonagy, Bronner, Proctor, Pennycook — et sur des cas documentés, de l'incendie de Rome aux deepfakes électoraux.</p>
    </div>
    <div class="grid grid-3">
      <a class="cell" href="definitions.html">
        <span class="k">I — Épistémologie</span>
        <h3>Définitions &amp; typologies</h3>
        <p>Popper, Hofstadter, Barkun, Reichstadt, Cassam. Les cinq règles de Taguieff, le millefeuille argumentatif, et la critique de la notion même de « complotisme ».</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="histoire.html">
        <span class="k">II — Généalogie</span>
        <h3>Une histoire du soupçon</h3>
        <p>De Catilina (63 av. J.-C.) à l'IA générative. Le complot de famine, Barruel, Simonini, Drumont, les Protocoles, McCarthy, JFK, QAnon, Doppelganger.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="psychologie.html">
        <span class="k">III — Matrice mentale</span>
        <h3>Psychologie de l'adhésion</h3>
        <p>Boltanski et l'angoisse de l'État-nation, le système monologique de Goertzel, la confiance épistémique de Fonagy, le narcissisme collectif, la pensée paresseuse.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="complots-reels.html">
        <span class="k">IV — Le socle du vrai</span>
        <h3>Complots réels &amp; agnotologie</h3>
        <p>Gladio, COINTELPRO, MK-Ultra, Tuskegee. Et la fabrication industrielle du doute : « le doute est notre produit » — Proctor, Oreskes &amp; Conway.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="diffusion.html">
        <span class="k">V — Économie de l'attention</span>
        <h3>Marché cognitif &amp; viralité</h3>
        <p>L'asymétrie virale mesurée par le MIT, le risque comparé des plateformes, l'infodémie, et pourquoi ce ne sont pas les bots qui expliquent la propagation.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="prevalence.html">
        <span class="k">VI — Mesure</span>
        <h3>Prévalence &amp; risques démocratiques</h3>
        <p>Les enquêtes Ifop 2018, 2019 et 2023, les données internationales, et l'effondrement de l'attachement à la démocratie au-delà d'un certain seuil d'adhésion.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="scientifiques.html">
        <span class="k">VII — Caution dévoyée</span>
        <h3>Quand la science bascule</h3>
        <p>Duesberg, Wakefield, Jones, Montagnier, Raoult, Henrion-Caude, Fourtillan. Intrusion épistémique, syndrome du Nobel, et le coût humain de l'expertise dévoyée.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="ufologie.html">
        <span class="k">VIII — Étude de cas</span>
        <h3>Controverses en ufologie</h3>
        <p>La méthodologie étrangeté × consistance du GEIPAN, la zététique, Jean-Pierre Petit, Avi Loeb, John Mack, Garry Nolan, von Däniken et la vague belge.</p>
        <span class="go">Lire →</span>
      </a>
      <a class="cell" href="resilience.html">
        <span class="k">IX — Contre-mesures</span>
        <h3>Debunking, prebunking, éducation</h3>
        <p>Ce qui marche, ce qui ne marche pas. L'inoculation psychologique, ses résultats et ses limites récentes — avec un test de classification en huit cas.</p>
        <span class="go">Lire →</span>
      </a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <blockquote>
      Le doute est notre produit, car c'est le meilleur moyen de concurrencer le corpus de faits qui existe dans l'esprit du grand public.
      <cite>Mémorandum interne de l'industrie du tabac, 1969 — cité par Robert N. Proctor</cite>
    </blockquote>
    <p class="note">Le complotisme populaire se trompe souvent de cible : se croyant dissident, il attaque la communauté scientifique indépendante, devenant l'auxiliaire involontaire des stratégies industrielles de production du doute — ou des opérations d'influence géopolitiques qui, elles, sont documentées.</p>
  </div>
</section>
""")

# ============================================================ DÉFINITIONS
PAGES["definitions.html"] = ("Définitions et typologies — Observatoire du complotisme",
"Popper, Hofstadter, Taguieff, Barkun, Reichstadt, Cassam : ce que la recherche appelle exactement une théorie du complot, et pourquoi la notion est aussi critiquée.",
r"""
<section class="pagehead">
  <div class="wrap">
    <span class="chapter-no">Section I — Épistémologie</span>
    <h1>Définir avant d'accuser</h1>
    <p class="lede">« Complotisme » et « conspirationnisme » sont en français largement synonymes, et tous deux récents. Leur usage flou n'est pas un détail : employée de façon trop englobante, l'étiquette devient une arme de disqualification qui étouffe la critique légitime des pouvoirs.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">1.1 — Étymologie</div><h2>Des mots plus jeunes que la chose</h2></div>
    <div class="prose">
      <p>L'expression « théorie du complot » est attestée en anglais dès 1870 dans <em>The Journal of Mental Science</em>, mais sa conceptualisation moderne date de l'après-guerre. En français, les néologismes sont bien plus tardifs : selon le Petit Robert, « conspirationniste » apparaît en 1986 et le substantif « conspirationnisme » en 1991 ; « conspirationniste » entre au Petit Larousse illustré en 2012. « Complotisme » est plus récent encore et ne se diffuse que dans les années 2010.</p>
      <p>Quand une nuance est marquée, elle est de deux ordres. <strong>Chronologique</strong> : le « conspirationnisme » aurait précédé le « complotisme », ce dernier désignant la forme contemporaine, médiatisée et diffuse du phénomène. <strong>D'échelle</strong> : le conspirationnisme désignerait une vision du monde structurée et idéologique — Esther Benbassa parle d'une vision affirmant que le cours de l'histoire est provoqué uniformément par l'action secrète d'un petit groupe désireux de réaliser un projet de contrôle — tandis que le complotisme renverrait à des adhésions plus ponctuelles. Aucune de ces distinctions ne fait consensus, et Taguieff, Reichstadt ou Giry emploient les deux termes sans hiérarchie stricte.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">1.2 — Définitions de référence</div><h2>Sept auteurs, sept angles</h2></div>
    <div class="grid grid-2">
      <div class="cell">
        <span class="k">1945 · Philosophie des sciences</span>
        <h3>Karl Popper</h3>
        <p>Dans <em>La Société ouverte et ses ennemis</em>, Popper nomme « théorie conspiratrice de la société » l'opinion selon laquelle expliquer un phénomène social consiste à découvrir les hommes ou les groupes qui ont intérêt à ce qu'il se produise. Il y voit une pseudo-explication qui néglige les effets non intentionnels et le déterminisme historique.</p>
        <p>Il ajoute un argument souvent oublié : si les complots existent bel et bien, les <em>théories</em> portant sur des complots concrets sont généralement fausses, parce que les complots réels réussissent rarement complètement et que les conspirateurs profitent rarement durablement de leurs plans. Popper décrit enfin le procédé comme une sécularisation des superstitions antiques : les dieux d'Homère, dont les intrigues expliquaient la guerre de Troie, sont remplacés par les monopoles, les capitalistes ou les sociétés secrètes.</p>
      </div>
      <div class="cell">
        <span class="k">1964 · Histoire politique</span>
        <h3>Richard Hofstadter</h3>
        <p>« The Paranoid Style in American Politics », publié dans <em>Harper's Magazine</em> en novembre 1964 et adapté d'une conférence donnée à Oxford l'année précédente, popularise l'idée d'un « style » récurrent de la vie politique américaine : surinterprétation, suspicion excessive, apocalyptisme.</p>
        <p>Hofstadter insiste sur deux points que la vulgarisation escamote : ce style n'est ni exclusivement de droite ni exclusivement de gauche, et il traverse toute l'histoire américaine — mouvement anti-maçonnique des années 1820, anti-catholicisme, maccarthysme, John Birch Society. Le trait distinctif n'est pas de voir des complots ici et là, mais d'en percevoir un « vaste » et « gigantesque » comme force motrice exclusive de l'Histoire.</p>
      </div>
      <div class="cell">
        <span class="k">2013 / 2021 · Complotologie</span>
        <h3>Pierre-André Taguieff</h3>
        <p>Philosophe et politiste, auteur du <em>Court traité de complotologie</em> (2013) et du « Que sais-je ? » <em>Les Théories du complot</em> (PUF, 2021). Il définit les théories du complot comme des explications naïves — ou supposées telles — s'opposant aux thèses officiellement soutenues, mettant en scène un ou plusieurs groupes agissant en secret pour réaliser un projet de domination, d'exploitation ou d'extermination.</p>
        <p>Son hypothèse : le complotisme répond à une demande de sens et de cohérence, et « réenchante le monde », fût-ce pour le peupler de démons. Ses travaux s'inscrivent dans le sillage de Popper, Arendt, Hofstadter et Léon Poliakov.</p>
      </div>
      <div class="cell">
        <span class="k">2003 · Science politique</span>
        <h3>Michael Barkun</h3>
        <p><em>A Culture of Conspiracy</em> pose trois principes : « rien n'arrive par accident », « rien n'est tel qu'il paraît », « tout est lié ». Barkun forge aussi la notion de <strong>savoir stigmatisé</strong> : une connaissance rejetée par les institutions établies, et que ses tenants revendiquent comme d'autant plus vraie qu'elle est marginalisée.</p>
        <p>Il observe que ces théories résistent aux canons traditionnels de la preuve parce qu'elles réduisent des phénomènes complexes à des causes simples.</p>
      </div>
      <div class="cell">
        <span class="k">2019 / 2023 · Veille</span>
        <h3>Rudy Reichstadt</h3>
        <p>Fondateur de Conspiracy Watch, membre de la commission Bronner, auteur de <em>L'Opium des imbéciles</em> (2019) et <em>Au cœur du complot</em> (2023). Il propose <strong>trois critères cumulatifs</strong> : (1) c'est toujours une accusation de complot, acte grave et répréhensible ; (2) une accusation jamais définitivement prouvée, qui se soustrait aux modalités traditionnelles d'administration de la preuve ; (3) une explication « inutile », moins plausible que les schémas explicatifs concurrents — en d'autres termes, une mauvaise théorie.</p>
        <p>Reichstadt reconnaît lui-même que l'usage du terme relève parfois d'une accusation hyperbolique qui a plus à voir avec la post-vérité qu'avec la réalité des faits.</p>
      </div>
      <div class="cell">
        <span class="k">2019 · Philosophie</span>
        <h3>Quassim Cassam</h3>
        <p>Dans <em>Conspiracy Theories</em> (University of Warwick), Cassam soutient que les « Conspiracy Theories » — avec majuscules — sont d'abord des formes de propagande politique dont la fonction est d'avancer un agenda idéologique. Elles se distinguent des théories ordinaires portant sur des complots par leur caractère spéculatif, contrariant, ésotérique, amateur et <strong>auto-scellé</strong> (<em>self-sealing</em>).</p>
        <p>C'est ce dernier trait qui est décisif : le dispositif est construit pour qu'aucune preuve ne puisse jamais le contredire.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">1.3 — Grammaire du soupçon</div><h2>Les cinq règles de la pensée conspirationniste</h2><p>Taguieff a isolé cinq principes axiomatiques qui structurent l'imaginaire conspirationniste accusatoire. Pris ensemble, ils rendent le système invulnérable.</p></div>
    <div class="rules">
      <div class="rule"><span class="no">01</span><div><h4>Rien n'arrive par accident</h4><p>Négation absolue du hasard, de la contingence et des coïncidences fortuites. C'est l'axiome fondateur : si un événement s'est produit, c'est qu'il a été voulu.</p></div></div>
      <div class="rule"><span class="no">02</span><div><h4>Tout résulte d'intentions cachées</h4><p>Et ces intentions sont malveillantes. La question <em>cui bono</em> — « à qui profite le crime ? » — devient l'outil analytique suprême, en postulant à tort que le bénéficiaire final d'un événement en est nécessairement l'architecte clandestin.</p></div></div>
      <div class="rule"><span class="no">03</span><div><h4>Rien n'est tel qu'il paraît être</h4><p>Rejet catégorique des apparences et de la réalité institutionnelle, systématiquement perçues comme des façades trompeuses.</p></div></div>
      <div class="rule"><span class="no">04</span><div><h4>Tout est lié, de façon occulte</h4><p>Des corrélations factices sont forgées entre des événements, des symboles ou des acteurs sociaux parfaitement autonomes, censées trahir une « ténébreuse alliance ».</p></div></div>
      <div class="rule"><span class="no">05</span><div><h4>Tout doit être passé au crible — sélectivement</h4><p>Règne de l'hypercriticisme : un doute implacable s'applique à tout discours officiel, mais se suspend curieusement dès qu'il s'agit d'évaluer les sources alternatives. C'est cette <strong>asymétrie</strong>, et non le doute lui-même, qui signe le basculement.</p></div></div>
    </div>
    <p class="note" style="margin-top:26px">Ces règles se matérialisent rhétoriquement par la <strong>conglobation</strong>, ou « millefeuille argumentatif » : une accumulation massive de détails hétéroclites, d'anomalies supposées, de citations tronquées et de questions rhétoriques. L'objectif n'est pas de produire une démonstration causale vérifiable, mais de saturer l'espace discursif pour rendre la réfutation point par point cognitivement et temporellement ruineuse. Taguieff le résume ainsi : à peine le lecteur a-t-il mis en évidence une erreur factuelle qu'il se trouve assailli par de nouvelles « preuves » douteuses.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">1.4 — Typologie</div><h2>Trois portées, du fait divers au cosmos</h2></div>
    <div class="tbl-wrap">
      <table>
        <thead><tr><th>Type (Barkun)</th><th>Portée</th><th>Exemples</th></tr></thead>
        <tbody>
          <tr><td><strong>Complot événementiel</strong></td><td>Un groupe est tenu responsable d'un événement unique et délimité.</td><td>L'assassinat de JFK, le 11-Septembre.</td></tr>
          <tr><td><strong>Complot systémique</strong></td><td>Le groupe vise le contrôle d'un pays, d'une région ou du monde entier.</td><td>Thèses visant les Juifs, les francs-maçons, l'Église catholique, les Illuminati.</td></tr>
          <tr><td><strong>Superconspiration</strong></td><td>Plusieurs complots hiérarchiquement imbriqués, avec au sommet une force maléfique lointaine et toute-puissante.</td><td>Le « Nouvel Ordre Mondial », QAnon.</td></tr>
        </tbody>
      </table>
    </div>

    <hr class="hr">

    <div class="section-head"><h2>Analyse critique contre pensée conspirationniste</h2></div>
    <div class="tbl-wrap">
      <table>
        <thead><tr><th>Cadre</th><th>Causalité historique</th><th>Statut de la preuve</th><th>Traitement du hasard</th></tr></thead>
        <tbody>
          <tr>
            <td><strong>Analyse critique / scientifique</strong></td>
            <td>Causalités multiples, systémiques, économiques et institutionnelles.</td>
            <td>Exige des preuves tangibles, réfutables, vérifiées indépendamment.</td>
            <td>Intègre la contingence, l'accident et les conséquences involontaires.</td>
          </tr>
          <tr>
            <td><strong>Pensée conspirationniste</strong></td>
            <td>Explication univoque, monocausale, centrée sur des intentions malveillantes.</td>
            <td>Spéculative ; l'absence de preuve — ou la preuve contraire — est lue comme la preuve du succès du complot.</td>
            <td>Négation absolue du hasard ; chaque anomalie est rattachée au plan occulte.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">1.5 — Contre-point</div><h2>La critique de la notion elle-même</h2></div>
    <div class="prose">
      <p>Un courant en sciences sociales — Julien Giry, Jack Bratich, Emmanuel Taïeb, Pierre France, Alessio Motta — met en garde contre l'usage « fourre-tout » et disqualifiant de la catégorie. Bratich, dans <em>Conspiracy Panics: Political Rationality and Popular Culture</em> (2008), analyse les « paniques conspirationnistes » comme des dispositifs de rationalité politique visant à délimiter le pensable.</p>
      <p>Giry alerte contre une conception « trop extensive, systématique et pathologisante » du complotisme, qui disqualifierait a priori toute critique des pouvoirs en fonction de préjugés ou de stéréotypes. Il pointe l'hétérogénéité des items mélangés dans certains sondages — l'assassinat de Kennedy, des préjugés racistes et la Terre plate dans une même échelle — et va jusqu'à décrire le complotisme comme un possible « aiguillon de la démocratie ».</p>
      <p>Ce courant ne nie pas l'existence du phénomène. Il met en garde contre l'anathème facile, et rejoint la mise en garde contre une approche réductrice et psychopathologisante qui envisagerait ces théories comme dénuées de sens. Emmanuel Taïeb propose de son côté une lecture idéologique : le complotisme est devenu un prêt-à-penser critique et politique qui prétend démonter la complexité du monde social en disant que les apparences sont trompeuses, et en désignant les ennemis à abattre.</p>
      <p>Cette tension traverse tout le dossier. Elle a une conséquence pratique : réserver le terme aux cas répondant aux critères stricts, maintenir le dialogue, et ne jamais confondre critique politique légitime et complotisme.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <blockquote>
      Le doute méthodique s'expose à la réfutation et révise ses conclusions face aux preuves. Le doute complotiste est sélectif — hypercritique envers la version officielle, non critique envers l'hypothèse du complot — et auto-immunisé.
      <cite>Le seuil de bascule à surveiller</cite>
    </blockquote>
  </div>
</section>
""")

# ============================================================ HISTOIRE
def ev(era, date, title, chip_cls, chip_txt, body):
    return f"""        <article class="ev" data-era="{era}">
          <div class="date">{date}</div>
          <h4>{title}</h4>
          <span class="chip {chip_cls}">{chip_txt}</span>
          <p>{body}</p>
        </article>"""

EVENTS = [
ev("anc","63 av. J.-C. — Rome","La conjuration de Catilina","c-doc","Complot réel",
"Lucius Sergius Catilina, sénateur ruiné après son échec au consulat, projette d'éliminer une partie de l'élite politique romaine et de prendre le pouvoir. Dénoncé par Cicéron devant le Sénat, il meurt à la bataille de Pistoia en 62 ; les conjurés restés à Rome — Lentulus, Cethegus — sont étranglés dans le Tullianum le 5 décembre 63. Le récit nous vient de Salluste (<em>De Catilinae coniuratione</em>) et des <em>Catilinaires</em>. Complot avéré, jugé, circonscrit : ce n'est pas encore une théorie du complot."),
ev("anc","64 apr. J.-C. — Rome","L'incendie de Rome et les chrétiens","c-per","Panique persécutrice",
"Après l'incendie du 18-24 juillet, la rumeur accuse Néron. Pour détourner les soupçons, il désigne — selon les <em>Annales</em> de Tacite, rédigées vers 115 — la communauté chrétienne, marginale et « détestée pour ses abominations ». Plusieurs centaines de chrétiens sont livrés aux bêtes, crucifiés ou transformés en torches. Cas fondateur de la désignation d'un bouc émissaire par le pouvoir."),
ev("anc","1321 — Sud-ouest de la France","Le complot des lépreux","c-per","Panique persécutrice",
"La rumeur veut que les lépreux, manipulés par les juifs eux-mêmes soudoyés par le roi musulman de Grenade selon Guillaume de Nangis, empoisonnent puits et fontaines. À Chinon, 160 juifs sont brûlés vifs. C'est la cristallisation du schéma du complot d'une minorité contre la chrétienté."),
ev("anc","1348-1351 — Europe","Peste noire : les pogroms de l'empoisonnement","c-per","Panique persécutrice",
"L'épidémie emporte 30 à 60 % de la population européenne — 25 à 50 millions de vies. L'accusation d'empoisonnement des puits déclenche des massacres d'une ampleur inédite : plus de 340 villes de l'Empire germanique touchées selon le <em>Memorbuch</em> de Nuremberg, environ 2 000 juifs brûlés vifs à Strasbourg le 14 février 1349 — alors que la peste n'avait pas encore atteint la ville. Dès 1882, Robert Höniger montrait que les massacres précédaient souvent l'épidémie. Carlo Ginzburg parle d'une obsession du complot sédimentée dans la mentalité populaire ; Taguieff y situe l'origine du motif du complot juif contre la société chrétienne."),
ev("anc","1307-1314 — France","Le procès des Templiers","c-con","Cas mixte",
"Le vendredi 13 octobre 1307, sur ordre de Philippe le Bel et avec l'aide de Guillaume de Nogaret, tous les Templiers de France sont arrêtés simultanément. Hérésie, idolâtrie — le culte de « Baphomet » —, reniement du Christ, sodomie : les chefs d'accusation sont largement fabriqués et les aveux arrachés sous la torture. L'ordre est dissous par la bulle <em>Vox in excelso</em> (1312), Jacques de Molay brûlé en mars 1314. Un vrai complot d'État — le roi convoite les biens de l'ordre — doublé d'une fabrication d'accusations, et devenu après coup une source inépuisable de mythes ésotériques."),
ev("mod","XVIII<sup>e</sup> siècle — France","Le complot de famine","c-fab","Théorie du complot",
"Sous l'Ancien Régime, une rumeur persistante affirme que la pénurie de pain et la hausse des prix sont orchestrées par le pouvoir royal et des profiteurs du marché pour affamer la population. Antécédent direct du complotisme moderne : la disette réelle est réinterprétée comme une intention."),
ev("mod","1797 — Londres / Édimbourg","Barruel et Robison : la matrice moderne","c-fab","Théorie fondatrice",
"L'abbé jésuite Augustin Barruel publie en exil ses <em>Mémoires pour servir à l'histoire du jacobinisme</em> (5 volumes, 1797-1799) : la Révolution serait l'aboutissement d'une conspiration multiséculaire des philosophes des Lumières, des francs-maçons et des Illuminés de Bavière. Simultanément et indépendamment, le physicien écossais John Robison, professeur à Édimbourg, publie <em>Proofs of a Conspiracy Against All the Religions and Governments of Europe</em>, accusant les Illuminati de Bavière — fondés par Adam Weishaupt en 1776, dissous en 1785-86 — d'avoir infiltré la maçonnerie. Succès européen immédiat. Dès l'élection présidentielle américaine de 1800, Thomas Jefferson est accusé d'être un agent des Illuminati."),
ev("mod","1806 — France","La lettre du capitaine Simonini","c-fab","Basculement antisémite",
"Barruel reçoit d'un mystérieux capitaine Simonini une lettre dénonçant les Juifs comme les véritables directeurs du complot maçonnique et les maîtres secrets des loges. C'est le point d'articulation entre le conspirationnisme anti-maçonnique et l'antisémitisme moderne."),
ev("mod","1826-1843 — États-Unis","La panique anti-maçonnique","c-con","Panique politique",
"La disparition en septembre 1826 de William Morgan, ancien franc-maçon de Batavia (New York) qui s'apprêtait à publier les secrets de l'ordre, déclenche une hystérie de plusieurs décennies. Sans preuve d'assassinat, les maçons sont soupçonnés. De cette indignation naît l'<em>Anti-Masonic Party</em>, premier tiers-parti de l'histoire américaine et premier à tenir une convention nationale de nomination (1831). Les effectifs maçonniques américains chutent d'environ 100 000 membres en 1827 à moins de 40 000 dix ans plus tard."),
ev("mod","1844-1886 — Europe","La littérature du complot judéo-maçonnique","c-fab","Théorie du complot",
"Une chaîne de publications sédimente le mythe : le roman <em>Coningsby</em> de Benjamin Disraeli (1844) dépeint les ministres des finances d'Europe comme affiliés à un réseau d'influence juif invisible ; l'ouvrage d'Edouard Emil Eckert (1862) en Allemagne ; le <em>Livre de Kahal</em> de Jacob Brafman (1869) en Russie ; et surtout <em>La France juive</em> d'Édouard Drumont (1886), pamphlet qui connaît 114 réimpressions en un an. Le chapitre du roman allemand <em>Biarritz</em> d'Hermann Goedsche (1868), mettant en scène des chefs de tribus juives réunis secrètement au cimetière de Prague, fournira la trame du faux à venir."),
ev("mod","1900-1903 — Paris / Russie","Les Protocoles des Sages de Sion","c-fab","Faux documenté",
"Fabriqués vers 1900-1901 à Paris par l'Okhrana, la police politique tsariste, sous la direction de Piotr Ratchkovski et avec l'aide du faussaire Matveï Golovinski. Le texte amalgame le chapitre de Goedsche et le <em>Dialogue aux enfers entre Machiavel et Montesquieu</em> de Maurice Joly (1864), pamphlet dirigé à l'origine contre Napoléon III. Première publication en 1903 dans le journal <em>Znamia</em> de Pavel Krouchevan, antisémite ayant fomenté le pogrom de Kichinev. Démystifié par le diplomate britannique Lucien Wolf en 1920, puis par Philip Graves du <em>Times</em> en 1921 qui démontre le plagiat, et enfin confirmé comme faux au procès de Berne (1934-35). Malgré tout, selon Norman Cohn, l'un des livres les plus lus au monde dans l'entre-deux-guerres. En 1922, Henry Ford finance la diffusion du <em>Juif international</em> qui s'en inspire."),
ev("xx","1924-1945 — Allemagne","Le complot « judéo-bolchevique »","c-fab","Théorie meurtrière",
"Nourri par les Protocoles, Hitler articule dans <em>Mein Kampf</em> antisémitisme racial, anticommunisme et mythe du complot judéo-bolchevique. Le terme se diffuse après 1924-25 sous l'influence d'Alfred Rosenberg. Après Stalingrad (février 1943), la propagande présente l'Allemagne comme le rempart de la civilisation occidentale contre la « menace judéo-bolchevique ». Ce mythe fournit la justification idéologique de la Shoah. Selon Cohn, les Protocoles se sont vendus à 120 000 exemplaires en Allemagne en une seule année."),
ev("xx","1936-1938 — URSS","Les procès de Moscou","c-per","Panique persécutrice d'État",
"Staline met en scène le complot pour éliminer ses rivaux : Zinoviev, Kamenev, puis Boukharine sont accusés d'appartenir à une « organisation militaire trotskiste antisoviétique » agissant sur ordre de Trotski et de puissances étrangères. Les aveux sont extorqués. Ces procès-spectacles ne sont que la vitrine de la Grande Terreur : selon les statistiques centrales du NKVD (Jansen &amp; Petrov, 2002), la seule opération n°00447 a condamné plus de 767 000 personnes, dont 387 000 exécutées entre août 1937 et novembre 1938."),
ev("xx","1950-1954 — États-Unis","Le maccarthysme","c-per","Panique persécutrice d'État",
"Le 9 février 1950, à Wheeling en Virginie-Occidentale, le sénateur Joseph McCarthy affirme détenir une liste de communistes infiltrés au département d'État. S'ensuit une chasse aux sorcières : millions d'Américains enquêtés, listes noires à Hollywood — Charlie Chaplin et Jules Dassin s'exilent —, carrières brisées. La loi McCarran (1950) vise « la conspiration communiste mondiale ». McCarthy est censuré par le Sénat en 1954."),
ev("xx","1953-1973 — États-Unis","MK-Ultra et Tuskegee","c-doc","Complot réel",
"Deux programmes réels qui alimenteront durablement la défiance : les expériences de manipulation mentale de la CIA (MK-Ultra), et l'étude de Tuskegee, où des patients afro-américains atteints de syphilis furent délibérément privés de traitement. Ces faits établis rappellent que la méfiance envers les institutions n'est pas nécessairement délirante — et c'est précisément ce qui les rend exploitables."),
ev("xx","1956-1971 — États-Unis","COINTELPRO","c-doc","Complot réel",
"Orchestré par J. Edgar Hoover au sein du FBI, le <em>Counter Intelligence Program</em> visait à surveiller, infiltrer, diffamer et détruire toute organisation jugée subversive : mouvements des droits civiques, gauche étudiante, et de manière prédominante le Black Panther Party. Désinformation, extorsion, harcèlement psychologique, assassinat ciblé de figures majeures comme Fred Hampton. Le programme est exposé après le vol de documents secrets dans une agence du FBI à Media, en 1971."),
ev("xx","Novembre 1964","Hofstadter et le « style paranoïaque »","c-neu","Analyse académique",
"L'essai fondateur paraît dans <em>Harper's Magazine</em>. Hofstadter y analyse une rhétorique politique récurrente — sentiment de dépossession, théories grandioses de conspiration, ennemi omnipotent — qu'il retrace des paniques anti-Illuminati et anti-maçonniques jusqu'à l'extrême droite des années 1950-60 et la campagne de Barry Goldwater. Il reste la matrice conceptuelle de l'étude du complotisme américain, alors même que l'expression « conspiracy theory » n'y apparaît pas."),
ev("xx","22 novembre 1963 — Dallas","L'assassinat de JFK","c-con","Tournant culturel",
"La Commission Warren conclut en septembre 1964 à la culpabilité du seul Lee Harvey Oswald. Mais l'assassinat d'Oswald par Jack Ruby deux jours après les faits, les zones d'ombre de l'enquête et les dissensions internes nourrissent d'innombrables thèses. En 1976-1979, la commission parlementaire HSCA conclut à la probabilité d'un complot sans l'incriminer précisément. Selon l'historien David Colon, les théories accusant la CIA ont été largement propagées par le KGB, qui lance dès le 26 novembre 1963 l'« opération Dragon » pour détourner les soupçons de l'URSS. Le film <em>JFK</em> d'Oliver Stone (1991) ancre la thèse dans la culture populaire. Sondage Gallup d'octobre 2023 (n=1 009) : 65 % des Américains pensent que d'autres personnes qu'Oswald étaient impliquées, contre 29 % pour la thèse du tireur isolé ; le gouvernement fédéral (20 %) et la CIA (16 %) arrivent en tête des suspects cités."),
ev("xx","1969-1976","L'alunissage en studio","c-fab","Théorie réfutée",
"La thèse selon laquelle les missions Apollo auraient été mises en scène est lancée par Bill Kaysing, ancien employé du fabricant de fusées Rocketdyne, dans son ouvrage auto-édité <em>We Never Went to the Moon</em> (1976). Elle est relancée en 2001 par un documentaire de la chaîne Fox. En France, 19 % des sondés y adhéraient encore en 2018 ; chez les 18-24 ans en 2023, 20 % — en hausse de 5 points depuis 2017."),
ev("xx","1972-1974 — Washington","Le Watergate","c-doc","Complot réel",
"Un vrai complot politique ourdi au sommet de l'État, révélé par une enquête de presse, aboutissant à la démission de Richard Nixon. Effet doublement paradoxal : il prouve que des conspirations existent réellement au cœur du pouvoir, et il installe durablement une culture de défiance qui alimentera ensuite tous les récits complotistes."),
ev("net","Années 1990","Le « Nouvel Ordre mondial »","c-fab","Superconspiration",
"Une élite secrète — financiers, francs-maçons, ONU, groupe Bilderberg — préparerait l'avènement d'un gouvernement mondial autoritaire abolissant les souverainetés nationales. Héritier direct des mythes anti-maçonniques et antijuifs, ce cadre englobant est réactivé dans les milieux d'extrême droite et survivalistes américains, puis transposé dans la culture populaire globale."),
ev("net","2001-2005","Le 11-Septembre et le mouvement Truther","c-fab","Théorie du complot",
"Les attentats du 11 septembre 2001 (2 977 morts) marquent l'entrée du complotisme dans l'ère numérique. Dès les semaines suivantes circulent la thèse du laisser-faire délibéré (LIHOP, <em>Let It Happen On Purpose</em>) et celle du pilotage complet par le gouvernement (MIHOP, <em>Make It Happen On Purpose</em>). Le documentaire <em>Loose Change</em> de Dylan Avery, diffusé à partir de 2005 notamment sur YouTube — créé la même année —, est visionné des centaines de millions de fois. La guerre d'Irak (2003), lancée sur de faux renseignements, nourrit rétrospectivement la suspicion."),
ev("cont","28 octobre 2017 —","QAnon","c-fab","Théorie du complot",
"QAnon naît avec les messages d'un utilisateur anonyme signant « Q Clearance Patriot » sur 4chan (section /pol/), puis migre sur 8chan/8kun. Héritier du « Pizzagate » (2016), le mouvement affirme qu'une cabale secrète d'élites satanistes et pédocriminelles associée au Parti démocrate contrôle le monde, et que Donald Trump mène contre elle une guerre secrète avant un jour de jugement, « The Storm ». Environ 5 000 « drops » jusqu'en décembre 2020, dont aucune prédiction ne s'est réalisée. Ses partisans jouent un rôle visible dans l'assaut du Capitole du 6 janvier 2021 — le « Q Shaman » Jacob Chansley pénètre dans l'hémicycle du Sénat. Les plateformes procèdent ensuite à des purges massives de comptes."),
ev("cont","2020 —","L'infodémie COVID-19","c-fab","Théorie du complot",
"Le 15 février 2020, à la Conférence de Munich sur la sécurité, le directeur général de l'OMS Tedros Adhanom Ghebreyesus alerte : la lutte ne porte pas seulement sur une épidémie mais sur une <em>infodémie</em>. Antonio Guterres évoque le 27 mars une « infodémie de désinformation ». Récits principaux : origine artificielle du virus, lien 5G, micropuces vaccinales, remèdes miracles. Une étude d'Islam et al. (<em>American Journal of Tropical Medicine and Hygiene</em>, 10 août 2020) attribue à une seule rumeur — l'alcool fortement concentré désinfecterait le corps — environ 800 décès, 5 876 hospitalisations et 60 cas de cécité complète après ingestion de méthanol. La théorie 5G a entraîné des incendies d'antennes-relais au Royaume-Uni."),
ev("cont","2020-2021 — États-Unis","« Stop the Steal » et le 6 janvier","c-fab","Théorie du complot",
"L'expression avait été forgée dès 2016 par le stratège républicain Roger Stone ; elle est relancée en 2020 et organisée par l'activiste Ali Alexander, avec une campagne de désinformation liée à Stone et Steve Bannon. Un groupe Facebook créé pendant le décompte gagne des centaines de milliers de membres avant sa suppression le 5 novembre 2020. Sur 62 recours en justice contestant l'élection présidentielle, 61 ont échoué — un taux de succès d'environ 1,5 % selon le décompte de <em>USA Today</em> repris par la Brookings Institution. Le mouvement culmine dans l'assaut du Capitole."),
ev("cont","2022 —","Ukraine : « dénazification », biolabs, Doppelganger","c-fab","Désinformation d'État",
"L'invasion du 24 février 2022 s'accompagne d'une intense guerre informationnelle. Poutine justifie l'« opération militaire spéciale » par la « dénazification » d'une Ukraine prétendument contrôlée par des nazis — récit forgé par les médias pro-Kremlin depuis l'Euromaïdan. La Russie diffuse aussi la théorie des « biolabs », réfutée notamment par la Haute Représentante de l'ONU pour le désarmement Izumi Nakamitsu. L'opération <strong>Doppelganger</strong>, révélée par EU DisinfoLab en septembre 2022, clone des sites de médias occidentaux authentiques (<em>Bild</em>, <em>The Guardian</em>, <em>20 Minutes</em>) pour diffuser de faux articles ; les entités russes Struktura et Social Design Agency sont sanctionnées par l'UE, et le département de la Justice américain saisit 32 noms de domaine en septembre 2024."),
ev("cont","2023-2024 —","L'IA générative","c-con","Facteur émergent",
"En mai 2023, une fausse image générée par IA d'une explosion près du Pentagone se diffuse et provoque une brève chute des marchés financiers. En septembre 2023, un deepfake audio vise le candidat Michal Šimečka à la veille des élections slovaques. En janvier 2024, un robocall imitant par deepfake la voix de Joe Biden appelle des électeurs du New Hampshire à ne pas voter. Le <em>Global Risks Report 2024</em> du Forum économique mondial, publié le 10 janvier 2024 et fondé sur 1 490 réponses d'experts, classe la désinformation manipulée n°1 des risques à deux ans. La recherche académique (Harvard Misinformation Review) invite toutefois à parler de « facteur » plutôt que de cause décisive : le battage médiatique sur l'IA doit être distingué des effets documentés."),
]

PAGES["histoire.html"] = ("Histoire du complotisme, de Catilina à l'IA — Observatoire du complotisme",
"Frise chronologique documentée : Catilina, la peste noire, les Templiers, Barruel, les Protocoles des Sages de Sion, McCarthy, JFK, COINTELPRO, QAnon, Doppelganger, deepfakes.",
"""
<section class="pagehead">
  <div class="wrap">
    <span class="chapter-no">Section II — Généalogie</span>
    <h1>Vingt siècles d'un même récit</h1>
    <p class="lede">Les historiens s'accordent sur un point : ce qui se répète, ce n'est pas le contenu, c'est la structure. Un ennemi caché, tout-puissant, malveillant ; un récit qui explique le chaos par une intention unique. Seules varient les cibles — lépreux, juifs, Templiers, jésuites, francs-maçons, Illuminati, communistes, « État profond » — et les technologies de diffusion.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="era-bar" role="group" aria-label="Filtrer par période">
      <button class="active" data-era="all">Toutes les périodes</button>
      <button data-era="anc">Antiquité &amp; Moyen Âge</button>
      <button data-era="mod">1700-1900</button>
      <button data-era="xx">XX<sup>e</sup> siècle</button>
      <button data-era="net">Internet &amp; 11-Septembre</button>
      <button data-era="cont">2010-2025</button>
    </div>
    <div class="tl">
""" + "\n".join(EVENTS) + """
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div class="eyebrow">Lecture transversale</div><h2>Ce qui change, ce qui ne change pas</h2></div>
    <div class="grid grid-2">
      <div class="cell">
        <span class="k">Invariant</span>
        <h3>La structure du récit</h3>
        <p>Norman Cohn (<em>Warrant for Genocide</em>, 1966), Hofstadter et Taguieff décrivent les mêmes éléments à des siècles de distance : un ennemi dissimulé et omnipotent, un refus du hasard, une explication unique pour un phénomène multifactoriel, et un dispositif qui réinterprète toute réfutation comme une preuve supplémentaire.</p>
        <p>Cohn définit l'antisémitisme le plus meurtrier comme la croyance que les juifs — tous les juifs, et partout — forment une conspiration décidée à ruiner puis dominer le reste de l'humanité.</p>
      </div>
      <div class="cell">
        <span class="k">Variable</span>
        <h3>L'infrastructure de diffusion</h3>
        <p>L'imprimerie diffuse les Protocoles ; la radio sert McCarthy et les nazis ; la télévision et le cinéma popularisent le doute — le <em>JFK</em> d'Oliver Stone en 1991 ; Internet et les forums lancent le mouvement Truther ; les réseaux sociaux et leurs algorithmes propulsent QAnon et l'infodémie ; l'IA générative produit désormais des contenus difficilement détectables.</p>
        <p>La nouveauté contemporaine n'est donc pas psychologique mais <strong>infrastructurelle</strong> : vitesse, échelle, indétectabilité.</p>
      </div>
    </div>
    <hr class="hr">
    <p class="note"><strong>Précautions.</strong> Plusieurs bilans humains font l'objet de fourchettes et doivent être présentés comme tels : nombre de morts du 6 janvier 2021 (5, 7 ou 8 selon que l'on inclut les décès différés et les suicides de policiers), ampleur exacte de la Grande Terreur, effectifs juifs des pogroms de la peste noire. L'attribution des Protocoles à Golovinski et à l'Okhrana, longtemps hypothétique, a été confirmée après l'ouverture des archives soviétiques (travaux de Mikhaïl Lépekhine). Enfin, cette synthèse privilégie l'espace occidental ; les traditions complotistes d'autres aires culturelles mériteraient un développement distinct.</p>
  </div>
</section>
""")
