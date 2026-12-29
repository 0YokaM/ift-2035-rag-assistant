# test_query.py
from core import retrieve, collection, MECHANISM_TASK

EVAL_SET = {
    "c'est quoi la beta-réduction": "Inventé en 1941 par Alonzo Church\n\nLa base de la théorie des langages de programmation\n\nInspiration de Lisp, Scheme, ML, Haskell, ...\n\n$$e ::= c \\mid x \\mid \\lambda x \\rightarrow e \\mid e_1 e_2$$\n\nSémantique:\n\n$$(\\lambda x \\rightarrow e_1) e_2 \\rightsquigarrow e_1[e_2/x] \\quad \\beta\\text{-réduction}$$\n\nIl y a aussi le renommage- $\\alpha$  et l'équivalence- $\\eta$ \n\nChapitre 1 de Hudak, 8 et 14 de Sethi, 5 de Pierce",

    "comment fonctionne foldr": "# *Un réducteur générique*\n\n*foldr :: (a → b → b) → b → [a] → b*\n\n*foldr op i ] = i*\n\n*foldr op i (x : xs) = x ‘op‘ foldr op i xs*\n\n*sum = foldr (+) 0*\n\n*prod = foldr (\\*) 1*\n\n*concat = foldr (++) ]*\n\nRemarque ( $\\eta$ -réduction sur les listes): *foldr (:) ] xs ≡ xs*",

    "quelle est la différence entre CBV et CBN": "## ***Ordre d'évaluation***\n\nChoix principal: évaluer les arguments avant ou après l'appel\n\nCBV = avant *appel par valeur*\n\nCBN = après *appel par nom*\n\n*let  $x = f 0$  in  $g x$* \n\noù  $g$  pourrait être  $g x = x + x$ \n\nou au contraire  $g x = 1$ \n\nCBV:  $x$  se réfère à la valeur du calcul nommé  $x$ \n\nCBN:  $x$  se réfère au calcul nommé  $x$",

    "qui a inventé le lambda-calcul": "Inventé en 1941 par Alonzo Church\n\nLa base de la théorie des langages de programmation\n\nInspiration de Lisp, Scheme, ML, Haskell, ...\n\n$$e ::= c \\mid x \\mid \\lambda x \\rightarrow e \\mid e_1 e_2$$\n\nSémantique:\n\n$$(\\lambda x \\rightarrow e_1) e_2 \\rightsquigarrow e_1[e_2/x] \\quad \\beta\\text{-réduction}$$\n\nIl y a aussi le renommage- $\\alpha$  et l'équivalence- $\\eta$ \n\nChapitre 1 de Hudak, 8 et 14 de Sethi, 5 de Pierce",

    "qu'est-ce que la récursion structurelle": "Toute fonction sur une liste *peut* s'écrire sous la forme suivante:\n\n*myfun .. [ ] .. = ...*\n\n*myfun .. (x : xs) .. = ... (myfun .. xs ..) ...*\n\nPour cette raison, c'est souvent un bon point de départ.\n\nOn appelle cela une *récursion structurelle*.\n\nC'est un parent très proche de l'*induction* sur les nombres naturels.\n\nC'est pas forcément la meilleure solution, cependant.",

    "qu'est-ce que le sucre syntaxique en Haskell": "# ***Sucre syntaxique en Haskell***\n\nHaskell permet la notation infixe et préfixe:  $1 + 2$  ou  $(+) 1\\ 2$ \n\nÀ l'inverse: *mod  $x \\ y$*  ou  *$x \\' \\text{mod} \\' y$* \n\nDéfinition de fonction:\n\n$$\\text{inc } x = x + 1 \\iff \\text{inc} = \\lambda x \\rightarrow x + 1$$\n\nExemple:\n\n$$\\text{double } op\\ x = op\\ x \\ x \\quad \\text{double} = \\lambda op \\rightarrow (\\lambda x \\rightarrow op\\ x \\ x)$$\n\n$$(*) \\' \\text{double} \\' 7 \\simeq \\text{double} (*) 7 :$$\n\n$$(\\lambda o \\rightarrow (\\lambda x \\rightarrow o\\ x \\ x)) (*) 7 \\rightsquigarrow (\\lambda x \\rightarrow (*)\\ x \\ x) 7 \\rightsquigarrow (*)\\ 77$$",

    "qu'est-ce qu'une valeur en lambda-calcul": "# ***Expressions et valeurs***\n\nUne *valeur* est une expression irréductible\n\nI.e. “pas de  $\\beta$ -redex”\n\nExemples: 2, 781,  $\\lambda x \\rightarrow [x, x], \\dots$ \n\nÉvaluer = réduire une expression à une valeur\n\nEst-ce que cela peut toujours se réduire à une valeur?",

    "qu'est-ce que la transparence référentielle": "# ***Transparence référentielle***\n\n $e_1$  et  $e_2$  sont strictement équivalentes si  $e_1 \\rightsquigarrow^* e_3$  et  $e_2 \\rightsquigarrow^* e_3$ \n\nRemplacer  $e_1$  par  $e_2$  dans une expression  $e$  ne change pas le résultat\n\nModulo renommage  $\\alpha$ , bien sûr\n\nC'est pour cela que l'ordre d'évaluation n'importe pas",

    "qu'est-ce que le typage dynamique vs statique": "## ***Genres de typeages***\n\nUn langage peut utiliser les types de deux manières:\n\n- • Typage dynamique: les *valeurs* portent leur type  \n  N'importe quelle variable peut contenir n'importe quelle valeur\n- • Typage statique: le type est associé aux *variables*  \n  Une variable ne peut contenir que des valeurs du type spécifié\n\nLe typeage est dit *fort* ou *faible* selon s'il est possible d'utiliser une opération sur une valeur du mauvais type\n\nCertains langages ne sont simplement pas typés du tout!",

    "qu'est-ce que le polymorphisme en Haskell": "Certaines fonctions peuvent avoir plusieurs types:\n\n```\nid_i :: Int → Int\n```\n\n```\nid_i x = x\n```\n\n```\nid_s :: String → String\n```\n\n```\nid_s x = x\n```\n\nOn peut alors utiliser une *variable de type*:\n\n```\nid ::  $\\alpha \\rightarrow \\alpha$\n```\n\n```\nid x = x\n```\n\nOn dit alors que la fonction est *polymorphe*",

    "quelles annotations de type sont recommandées en Haskell": "# ***Inférence de types***\n\nEn Haskell, il n'est pas indispensable d'écrire les types\n\n```\n% hugs\n[...]\nPrelude> :type \\ o x -> o x x\n\\o x -> o x x :: (a -> a -> b) -> a -> b\nPrelude>\n```\n\nLes annotations de type sont recommandées:\n\n- • Meilleurs messages d'erreur\n- • Documentation",

    "qu'est-ce que le polymorphisme avec type classes": "# ***Polymorphisme avec Type Classes***\n\n*applymin f x y*\n\n|  $x \\leq y = f x y$ \n\n| otherwise =  $f y x$ \n\n $x$  et  $y$  peuvent être de type Float, Int, mais pas Int  $\\rightarrow$  Int\n\n*applymin* :: Ord  $\\alpha \\Rightarrow (\\alpha \\rightarrow \\alpha \\rightarrow \\beta) \\rightarrow \\alpha \\rightarrow \\alpha \\rightarrow \\beta$ \n\nMême chose pour l'opération d'égalité, l'addition, ....:\n\n(==) :: Eq  $\\alpha \\Rightarrow \\alpha \\rightarrow \\alpha \\rightarrow \\text{Bool}$ \n\n(+) :: Num  $\\alpha \\Rightarrow \\alpha \\rightarrow \\alpha \\rightarrow \\alpha$",

    "qu'est-ce qu'un type de données algébrique": "# *Créer de nouveaux types*\n\n## *Types de données algébriques*\n\n$$\\begin{aligned} \\text{data } t = & Tag_1 \\tau_{11} \\dots \\tau_{1n} \\\\ & | Tag_2 \\tau_{21} \\dots \\tau_{2n'} \\\\ & | \\dots \\\\ & | Tag_m \\tau_{m1} \\dots \\tau_{mn''} \\end{aligned}$$\n\nListes: `data List  $\\alpha$  = Nil | Cons  $\\alpha$  (List  $\\alpha$ )`\n\nProduits: `data Pair  $\\alpha$   $\\beta$  = Pair  $\\alpha$   $\\beta$` \n\nSommes: `data Either  $\\alpha$   $\\beta$  = Left  $\\alpha$  | Right  $\\beta$` \n\nNull: `data Maybe  $\\alpha$  = Nothing | Just  $\\alpha$` \n\nOn peut aussi créer des alias avec `type  $t = \\tau$`",

    "qu'est-ce que le renommage alpha": "## ***Renommage $\\alpha$ (exemples)***\n\n$$\\lambda x \\rightarrow e \\simeq \\lambda y \\rightarrow e[y/x] \\quad \\text{si } y \\notin \\text{fv}(e)$$\n\nExemples:\n\n$$\\lambda x \\rightarrow x + y \\simeq \\lambda z \\rightarrow z + y$$\n\n$$f x = (x + 1, \\lambda x \\rightarrow x + 1) \\simeq f y = (y + 1, \\lambda x \\rightarrow x + 1)$$\n\n$$f x = (x + 1, \\lambda y \\rightarrow y + 1) \\simeq f y = (y + 1, \\lambda z \\rightarrow z + 1)$$\n\nMais:\n\n$$\\lambda x \\rightarrow x + y \\neq \\lambda y \\rightarrow y + y$$",

    "qu'est-ce que l'équivalence eta": "# Équivalence $\\eta$\n\nEn plus de la réduction  $\\beta$  et du renommage  $\\alpha$ , le  $\\lambda$ -calcul défini aussi l'équivalence  $\\eta$ :\n\n$$\\lambda x \\rightarrow e x \\simeq e \\quad (\\text{si } x \\text{ pas “utilisé” dans } e)$$\n\nCette règle n'est pas utilisée aussi couramment\n\nVariantes:\n\n$$(\\text{fst } e, \\text{snd } e) \\rightsquigarrow e$$\n\n$$\\text{if } e \\text{ then } \\text{True} \\text{ else } \\text{False} \\rightsquigarrow e$$\n\n $\\beta$  = “application d’un destructeur à son constructeur”\n\n $\\eta$  = “application d’un constructeur à son destructeur”",

    "qu'est-ce que les fonctions d'ordre supérieur": "# ***Fonctions d'ordre supérieur***\n\nLes fonctions sont des objets normaux: objets de *première classe*\n\nOn peut les passer en argument\n\nLes renvoyer comme valeur de retour\n\nLes stocker dans des structures de données",

    "qu'est-ce que le currying": "## ***Concepts: Fonctions et variables***\n\n- • Variables locales, portée\n- • Évaluation CBV, CBN, paresseuse\n- • Fonctions d'ordre supérieur\n- • Currying, fermetures",

    "qu'est-ce qu'une fermeture (closure)": "# ***Fermetures***\n\n $\\lambda x \\rightarrow o x x$  a besoin d'un contexte qui défini  $o$ \n\nUne fermeture associe une fonction à son environnement:  $\\lambda^E x \\rightarrow e$ \n\nOn distingue entre les expressions  $\\lambda x \\rightarrow e$  et les valeurs  $\\lambda^E x \\rightarrow e$ \n\n$$\\begin{aligned} (E; \\lambda x \\rightarrow e) & \\rightsquigarrow (E; \\lambda^E x \\rightarrow e) \\\\ (E_2; (\\lambda^{E_1} x \\rightarrow e_1) e_2) & \\rightsquigarrow (E_1, x \\mapsto e_2; e_1) \\end{aligned}$$\n\nSeules les variables *libres* dans  $e$  sont nécessaires dans  $E$",

    "qu'est-ce que la portée statique vs dynamique": "## ***Portée statique***\n\nLa *portée* et dite *statique* ou *lexicale* si elle est délimitée textuellement\n\nLa déclaration correspondant à un usage de variable est la déclaration précédente la plus *proche* dans le texte\n\nPlusieurs déclarations d'un même identificateur peuvent être actives\n\nlet *double*  $o x = o \\ x \\ x$ \n\n $f = \\text{double} (+)$ \n\n $g = \\text{double} (*)$ \n\n $o = \\lambda o \\rightarrow o$ \n\nin  $f \\ 3 + g \\ 4$",

    "qu'est-ce que le lambda-calcul typé (STLC)": "# Sémantique statique de STLC\n\n$$\\Gamma, x: \\tau \\vdash x : \\tau$$\n\n$$\\frac{\\Gamma \\vdash e_1 : \\alpha \\rightarrow \\beta \\quad \\Gamma \\vdash e_2 : \\alpha}{\\Gamma \\vdash e_1 e_2 : \\beta}$$\n\n$$\\frac{\\Gamma, x: \\tau_1 \\vdash e : \\tau_2}{\\Gamma \\vdash \\lambda x: \\tau_1 \\rightarrow e : \\tau_1 \\rightarrow \\tau_2}$$\n\n$$\\Gamma \\vdash n : \\text{Int} \\quad \\Gamma \\vdash (+) : \\text{Int} \\rightarrow \\text{Int} \\rightarrow \\text{Int}$$",

    "qu'est-ce que System F": "# ***Polymorphisme en $\\lambda$ -calcul***\n\nLe  $\\lambda$ -calcul typé avec polymorphisme s'appelle *System F*\n\nCœur des langages OCaml/Haskell (en théorie et en pratique)\n\n$$e ::= c \\mid x \\mid \\lambda x : \\tau \\rightarrow e \\mid e_1 e_2 \\mid \\Lambda t \\rightarrow e \\mid e[\\tau]$$\n$$\\tau ::= \\text{Int} \\mid \\tau_1 \\rightarrow \\tau_2 \\mid t \\mid \\forall t.\\tau$$\n\nLa fonction identité est en fait traduite comme suit:\n\n$$id :: \\forall \\alpha.\\alpha \\rightarrow \\alpha$$\n\n$$id = \\Lambda \\alpha \\rightarrow \\lambda x : \\alpha \\rightarrow x$$\n\n$$\\text{réponse} = id[\\text{Int}] 42$$\n\nInventé en 1972/1974 par Girard/Reynolds",

    "qu'est-ce que la correspondance de Curry-Howard": "Intime connection entre logique et langages de programmation\n\n$$\\frac{\\Gamma \\vdash e_1 : \\alpha \\rightarrow \\beta \\quad \\Gamma \\vdash e_2 : \\alpha}{\\Gamma \\vdash e_1 e_2 : \\beta} \\quad \\text{vs} \\quad \\frac{P_1 \\Rightarrow P_2 \\quad P_1}{P_2}$$\n\nLa règle de typage de l'application correspond au *modus ponens*\n\nLa  $\\beta$ -réduction correspond au *cut-elimination*\n\nType = Proposition; Programme = Preuve\n\n$$\\frac{\\Gamma \\vdash e : \\forall t. \\tau_2}{\\Gamma \\vdash e[\\tau_1] : \\tau_2[\\tau_1/t]} \\quad \\text{vs} \\quad \\frac{\\forall x. P}{P[e/x]}$$\n\nIl n'existe pas de fonction de type  $\\forall t_1, t_2. t_1 \\rightarrow t_2$",
}

if __name__ == "__main__":
    length = len(EVAL_SET)
    hits = {k: 0 for k in range(1, 9)}

    for question, expected_doc in EVAL_SET.items():
        docs = [doc for doc, _ in retrieve(question, MECHANISM_TASK, 8)]
        
        # Check using the first 80 chars to be robust against minor whitespace/formatting diffs
        snippet = expected_doc[:80]
        
        for k in range(1, 9):
            if any(snippet in doc for doc in docs[:k]):
                hits[k] += 1
        
        if not any(snippet in doc for doc in docs):
            print(f"MISS (not in top 8): {question}")

    for k in range(1, 9):
        print(f"Recall@{k}: {hits[k] / length:.2f}")