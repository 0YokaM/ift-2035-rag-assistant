

{0}------------------------------------------------

## ***Glace vanille impérative***

1. 1. Séparer les jaunes et les blancs de 2 œufs
2. 2. Garder les blancs au réfrigérateur!
3. 3. Ajouter  $\frac{1}{2}$  tasse de sucre aux jaunes!
4. 4. Y ajouter les graines d'une (voire  $1\frac{1}{2}$ ) gousse de vanille!
5. 5. Brasser vigoureusement (ça devient un peu blanchâtre)!
6. 6. Battre 2dl de crème!
7. 7. Battre les blancs en neige!
8. 8. Mélanger le tout et mettre au congélateur!

{1}------------------------------------------------

# ***Glace vanille fonctionnelle***

{2}------------------------------------------------

Inventé en 1941 par Alonzo Church

La base de la théorie des langages de programmation

Inspiration de Lisp, Scheme, ML, Haskell, ...

$$e ::= c \mid x \mid \lambda x \rightarrow e \mid e_1 e_2$$

Sémantique:

$$(\lambda x \rightarrow e_1) e_2 \rightsquigarrow e_1[e_2/x] \quad \beta\text{-réduction}$$

Il y a aussi le renommage- $\alpha$  et l'équivalence- $\eta$ 

Chapitre 1 de Hudak, 8 et 14 de Sethi, 5 de Pierce

{3}------------------------------------------------

Créé en 1990 par un comité académique  
Consolidation de Miranda, Hope, LazyML, ...

Langage fonctionnel *pur*

*Avoid success at all costs*

Langages de la famille: Haskell, OCaml, Reason, F#, Coq, SML

Utilisés dans l'industrie par:

Jane Street, Standard Chartered, J.P. Morgan, Facebook, BAE  
Systems, Crédit Suisse, Microsoft, Docker, Wolfram, ...

{4}------------------------------------------------

*inc* :: Int → Int

*inc*  $x = x + 1$ 

*gcd* :: Int → Int → Int

*gcd*  $x \ y =$  if  $x < y$  then *gcd*  $y \ x$   
else if  $y == 0$  then  $x$   
else *gcd*  $y \ (mod \ x \ y)$ 

{5}------------------------------------------------

*inc* :: Int → Int

*inc*  $x = x + 1$ 

*gcd* :: Int → Int → Int

*gcd*  $x \ y$  =

let  $\gcd' x 0 = x$ 

 $\gcd' x \ y = \gcd' y (x \ \bmod \ y)$ 

in if  $x < y$  then  $\gcd' y \ x$  else  $\gcd' x \ y$ 

{6}------------------------------------------------

```
mylength [] = 0
```

```
mylength (_ : xs) = mylength xs + 1
```

```
myelem _ [] = False
```

```
myelem x (y : ys) = x == y || myelem x ys
```

```
[]      ++ ys = ys
```

```
(x : xs) ++ ys = x : (xs ++ ys)
```

{7}------------------------------------------------

Toute fonction sur une liste *peut* s'écrire sous la forme suivante:

*myfun .. [ ] .. = ...*

*myfun .. (x : xs) .. = ... (myfun .. xs ..) ...*

Pour cette raison, c'est souvent un bon point de départ.

On appelle cela une *récursion structurelle*.

C'est un parent très proche de l'*induction* sur les nombres naturels.

C'est pas forcément la meilleure solution, cependant.

{8}------------------------------------------------

# ***Sucre syntaxique en Haskell***

Haskell permet la notation infixe et préfixe:  $1 + 2$  ou  $(+) 1\ 2$ 

À l'inverse: *mod  $x \ y$*  ou  *$x \' \text{mod} \' y$* 

Définition de fonction:

$$\text{inc } x = x + 1 \iff \text{inc} = \lambda x \rightarrow x + 1$$

Exemple:

$$\text{double } op\ x = op\ x \ x \quad \text{double} = \lambda op \rightarrow (\lambda x \rightarrow op\ x \ x)$$

$$(*) \' \text{double} \' 7 \simeq \text{double} (*) 7 :$$

$$(\lambda o \rightarrow (\lambda x \rightarrow o\ x \ x)) (*) 7 \rightsquigarrow (\lambda x \rightarrow (*)\ x \ x) 7 \rightsquigarrow (*)\ 77$$

{9}------------------------------------------------

# ***Expressions et valeurs***

Une *valeur* est une expression irréductible

I.e. “pas de  $\beta$ -redex”

Exemples: 2, 781,  $\lambda x \rightarrow [x, x], \dots$ 

Évaluer = réduire une expression à une valeur

Est-ce que cela peut toujours se réduire à une valeur?

{10}------------------------------------------------

$$power\ x 0 = 1$$

$$power\ x y = x * (power\ x (y - 1))$$

$$power\ 3\ 2 \rightsquigarrow 3 * (power\ 3\ (2 - 1))$$

$$\rightsquigarrow 3 * (power\ 3\ 1) \rightsquigarrow 3 * (3 * (power\ 3\ (1 - 1)))$$

$$\rightsquigarrow 3 * (3 * (power\ 3\ 0)) \rightsquigarrow 3 * (3 * 1) \rightsquigarrow 3 * 3 \rightsquigarrow 9$$

Un autre exemple: ***double power 3***

{11}------------------------------------------------

## ***Ordre d'évaluation***

¿ ¿ *double* (\*) (1 + 2) ? ?

{12}------------------------------------------------

# ***Ordre d'évaluation***

¿ ¿ ***double (\*) (1 + 2)*** ? ?

¡Indifférent!

***double (\*) (1 + 2)*** ~> ***double (\*) 3*** ~> ***3 \* 3*** ~> ***9***

***double (\*) (1 + 2)*** ~> ***(1 + 2) \* (1 + 2)*** ~> ... ~> ***9***

Propriété fondamentale d'un langage fonctionnel pur

{13}------------------------------------------------

# *L'ordre importe quand même*

*power x y = if y = 0 then 1 else x \* (power x (y - 1))*

*power 3 0*

- ~ *if 0 = 0 then 1 else 3 \* (power 3 (0 - 1))*
- ~ *if 0 = 0 then 1 else 3 \* (power 3 (-1))*
- ~ *if 0 = 0 then 1 else 3 \* (if -1 = 0 then 1 else 3 \* (*

Haskell garanti qu'il termine si c'est possible

{14}------------------------------------------------

# ***Transparence référentielle***

 $e_1$  et  $e_2$  sont strictement équivalentes si  $e_1 \rightsquigarrow^* e_3$  et  $e_2 \rightsquigarrow^* e_3$ 

Remplacer  $e_1$  par  $e_2$  dans une expression  $e$  ne change pas le résultat

Modulo renommage  $\alpha$ , bien sûr

C'est pour cela que l'ordre d'évaluation n'importe pas

{15}------------------------------------------------

Système de classification qui a deux origines indépendentes:

- • Logique mathématique: introduits pour éviter des problèmes tels que le paradoxe de Russell
- • Langages de programmation: besoin de distinguer des valeurs de natures différentes (e.g. différente taille)

Un *type* est comme un ensemble d'objets similaires

Similaires = acceptent les même opérations

{16}------------------------------------------------

## ***Genres de typeages***

Un langage peut utiliser les types de deux manières:

- • Typage dynamique: les *valeurs* portent leur type  
  N'importe quelle variable peut contenir n'importe quelle valeur
- • Typage statique: le type est associé aux *variables*  
  Une variable ne peut contenir que des valeurs du type spécifié

Le typeage est dit *fort* ou *faible* selon s'il est possible d'utiliser une opération sur une valeur du mauvais type

Certains langages ne sont simplement pas typés du tout!

{17}------------------------------------------------

# ***Types en Haskell***

¿ ¿ *3 + power* ? ?

¿ ¿ *double 1 2* ? ?

{18}------------------------------------------------

¿ ¿ *3 + power* ? ?

¿ ¿ *double 1 2* ? ?

Chaque expression *e* a un type  $\tau$ :

Notation Haskell: *e* ::  $\tau$ 

Si *v*<sub>1</sub> ::  $\tau$  et *v*<sub>2</sub> ::  $\tau$ , ils peuvent être utilisés aux mêmes endroits

*3* :: Int , *3.14* :: Float, True :: Bool,

*power* :: Int  $\rightarrow$  Int  $\rightarrow$  Int

{19}------------------------------------------------

Certaines fonctions peuvent avoir plusieurs types:

```
id_i :: Int → Int
```

```
id_i x = x
```

```
id_s :: String → String
```

```
id_s x = x
```

On peut alors utiliser une *variable de type*:

```
id ::  $\alpha \rightarrow \alpha$
```

```
id x = x
```

On dit alors que la fonction est *polymorphe*

{20}------------------------------------------------

# ***Inférence de types***

En Haskell, il n'est pas indispensable d'écrire les types

```
% hugs
[...]
Prelude> :type \ o x -> o x x
\o x -> o x x :: (a -> a -> b) -> a -> b
Prelude>
```

Les annotations de type sont recommandées:

- • Meilleurs messages d'erreur
- • Documentation

{21}------------------------------------------------

# *Types structurés*

Paires:  $(e_1, e_2)$ , `fst`, `snd`

de type:  $(\tau_1, \tau_2)$ 

Listes: `[]`,  $e_h : e_t$ ,  $[e_1, \dots, e_n], `head`, `tail`$ 

de type:  $[\tau]$ 

 $(1, 2) : (\text{Int}, \text{Int})$ 

 $(1, (2, 3)) : (\text{Int}, (\text{Int}, \text{Int}))$ 

 $(1, [2, 3]) : (\text{Int}, [\text{Int}])$ 

 $[1, [2, 3]] : \text{Error}$ 

 $[[1], [2, 3]] : [[\text{Int}]]$ 

 $[(1, 2), (2, 3)] : [(\text{Int}, \text{Int})]$ 

{22}------------------------------------------------

## ***Exemples***

***`length :: [ $\alpha$ ] → Int`***

***`length [] = 0`***

***`length (_ : xs) = length xs + 1`***

{23}------------------------------------------------

# ***Exemples***

*length ::  $[\alpha] \rightarrow \text{Int}$* 

*length  $] = 0$* 

*length  $( - : xs ) = \text{length} xs + 1$* 

*zip ::  $([\alpha], [\beta]) \rightarrow [(\alpha, \beta)]$* 

*zip  $(], -) = ]$* 

*zip  $(-, ]) = ]$* 

*zip  $(x : xs, y : ys) = (x, y) : zip (xs, ys)$* 

{24}------------------------------------------------

*length* ::  $[\alpha] \rightarrow \text{Int}$ 

*length*  $] = 0$ 

*length* ( :  $xs$  ) = *length*  $xs$  + 1

*zip* ::  $([\alpha], [\beta]) \rightarrow [(\alpha, \beta)]$ 

*zip* (  $], -$  ) =  $]$ 

*zip* ( ,  $]]$  ) =  $]]$ 

*zip* (  $x : xs, y : ys$  ) = (  $x, y$  ) : *zip* (  $xs, ys$  )

Pourquoi pas:

*length*  $xs$  = if  $xs == ]$  then 0 else *length* ( *tail*  $xs$  ) + 1

{25}------------------------------------------------

# ***Polymorphisme avec Type Classes***

*applymin f x y*

|  $x \leq y = f x y$ 

| otherwise =  $f y x$ 

 $x$  et  $y$  peuvent être de type Float, Int, mais pas Int  $\rightarrow$  Int

*applymin* :: Ord  $\alpha \Rightarrow (\alpha \rightarrow \alpha \rightarrow \beta) \rightarrow \alpha \rightarrow \alpha \rightarrow \beta$ 

Même chose pour l'opération d'égalité, l'addition, ....:

(==) :: Eq  $\alpha \Rightarrow \alpha \rightarrow \alpha \rightarrow \text{Bool}$ 

(+) :: Num  $\alpha \Rightarrow \alpha \rightarrow \alpha \rightarrow \alpha$ 

{26}------------------------------------------------

# *Créer de nouveaux types*

## *Types de données algébriques*

$$\begin{aligned} \text{data } t = & Tag_1 \tau_{11} \dots \tau_{1n} \\ & | Tag_2 \tau_{21} \dots \tau_{2n'} \\ & | \dots \\ & | Tag_m \tau_{m1} \dots \tau_{mn''} \end{aligned}$$

Listes: `data List  $\alpha$  = Nil | Cons  $\alpha$  (List  $\alpha$ )`

Produits: `data Pair  $\alpha$   $\beta$  = Pair  $\alpha$   $\beta$` 

Sommes: `data Either  $\alpha$   $\beta$  = Left  $\alpha$  | Right  $\beta$` 

Null: `data Maybe  $\alpha$  = Nothing | Just  $\alpha$` 

On peut aussi créer des alias avec `type  $t = \tau$` 

{27}------------------------------------------------

# Exemples sur arbres

data *Tree*  $\alpha = \text{Leaf} \mid \text{Node} (\text{Tree} \alpha) \alpha (\text{Tree} \alpha)$ 

*sum* :: *Tree* Int  $\rightarrow$  Int

*sum Leaf* = 0

*sum* (*Node*  $t_l$   $n$   $t_r$ ) = *sum*  $t_l + n$  + *sum*  $t_r$ 

*insert* :: *Tree* Int  $\rightarrow$  Int  $\rightarrow$  *Tree* Int

*insert Leaf*  $n = \text{Node} \text{Leaf} n \text{Leaf}$ 

*insert* (*Node*  $t_l$   $m$   $t_r$ )  $n$ 

|  $n < m = \text{Node} (\text{insert} t_l n) m t_r$ 

| otherwise = *Node*  $t_l$   $m$  (*insert*  $t_r n$ )

{28}------------------------------------------------

# ***Manipulation de listes***

$$(++) :: [a] \rightarrow [a] \rightarrow [a]$$

$$] ++ ys = ys$$

$$(x : xs) ++ ys = x : (xs ++ ys)$$

Est-ce que  $xs ++ ] \equiv xs$  ?

Est-ce qu'on peut le prouver ?

Qu'est-ce que cela implique ?

{29}------------------------------------------------

## ***Efficacité de la concaténation***

Combien d'opérations sont-elle nécessaires pour évaluer:

$$([1, 2, 3] ++ [4, 5, 6]) ++ [7, 8, 9]$$

Qu'en est-il de

$$[1, 2, 3] ++ ([4, 5, 6] ++ [7, 8, 9])$$

Qu'elle est l'associativité de ++ ?

{30}------------------------------------------------

# ***Inverser les listes***

*reverse* ::  $[a] \rightarrow [a]$ 

*reverse*  $] = [$ 

*reverse*  $(x : xs) =??$ 

{31}------------------------------------------------

# ***Inverser les listes***

*reverse* ::  $[a] \rightarrow [a]$ 

*reverse*  $] = [$ 

*reverse*  $(x : xs) =??$ 

Inférence du type?

{32}------------------------------------------------

Règle fondamentale du  $\lambda$ -calcul et de beaucoup de langages:

Renommer une variable ne change pas la sémantique pour autant que la déclaration et toutes les références sont renommées ensemble

⇒ Le nom des variables n'a pas d'importance!

Plus formellement:

$$\lambda x \rightarrow e \quad \simeq \quad \lambda y \rightarrow e[y/x]$$

$$\text{let } x = e_1 \text{ in } e_2 \quad \simeq_{\lambda} \quad \text{let } y = e_1 \text{ in } (e_2[y/x])$$

$$\text{let } x = e_1 \text{ in } e_2 \quad \simeq_H \quad \text{let } y = e_1[y/x] \text{ in } (e_2[y/x])$$

{33}------------------------------------------------

## ***Renommage $\alpha$ (exemples)***

$$\lambda x \rightarrow e \simeq \lambda y \rightarrow e[y/x] \quad \text{si } y \notin \text{fv}(e)$$

Exemples:

$$\lambda x \rightarrow x + y \simeq \lambda z \rightarrow z + y$$

$$f x = (x + 1, \lambda x \rightarrow x + 1) \simeq f y = (y + 1, \lambda x \rightarrow x + 1)$$

$$f x = (x + 1, \lambda y \rightarrow y + 1) \simeq f y = (y + 1, \lambda z \rightarrow z + 1)$$

Mais:

$$\lambda x \rightarrow x + y \neq \lambda y \rightarrow y + y$$

{34}------------------------------------------------

# Équivalence $\eta$

En plus de la réduction  $\beta$  et du renommage  $\alpha$ , le  $\lambda$ -calcul défini aussi l'équivalence  $\eta$ :

$$\lambda x \rightarrow e x \simeq e \quad (\text{si } x \text{ pas “utilisé” dans } e)$$

Cette règle n'est pas utilisée aussi couramment

Variantes:

$$(\text{fst } e, \text{snd } e) \rightsquigarrow e$$

$$\text{if } e \text{ then } \text{True} \text{ else } \text{False} \rightsquigarrow e$$

 $\beta$  = “application d’un destructeur à son constructeur”

 $\eta$  = “application d’un constructeur à son destructeur”

{35}------------------------------------------------

## ***Répétition uniforme***

```
type Polygon = [(Int, Int)]
transX :: Int → Polygon → Polygon
transX o ] = ]
transX o ((x, y) : vs) = (o + x, y) : trasX o vs
toupper ] = ]
toupper (c : cs) = let c' = if c ≥ 'a' && c ≤ 'z'
                                                          
                        
              
            
        
    
```

{36}------------------------------------------------

*map :: (a → b) → ([a] → [b])*

*map f ] = ]*

*map f (x : xs) = f x : map f xs*

*transX o vs = map (λ(x, y) → (o + x, y)) vs*

*toupper s = map toupper' s*

*where toupper'c = if c ≥ 'a' && c ≤ 'z'  
then c - 'a' + 'A' else c*

{37}------------------------------------------------

# ***Fonctions d'ordre supérieur***

Les fonctions sont des objets normaux: objets de *première classe*

On peut les passer en argument

Les renvoyer comme valeur de retour

Les stocker dans des structures de données

{38}------------------------------------------------

*double o x = o x x*

En réalité:

*double 
$$\equiv \lambda o \rightarrow (\lambda x \rightarrow (o \ x) \ x)$$*

Donc

*double (+) 
$$\sim \lambda x \rightarrow (+) \ x \ x$$*

{39}------------------------------------------------

# ***Réductions de listes***

*sum* :: [Int] → Int

*sum* ] = 0

*sum* (x : xs) = x + *sum* xs

*prod* :: [Int] → Int

*prod* ] = 1

*prod* (x : xs) = x \* *prod* xs

{40}------------------------------------------------

# *Un réducteur générique*

*foldr :: (a → b → b) → b → [a] → b*

*foldr op i ] = i*

*foldr op i (x : xs) = x ‘op‘ foldr op i xs*

*sum = foldr (+) 0*

*prod = foldr (\*) 1*

*concat = foldr (++) ]*

Remarque ( $\eta$ -réduction sur les listes): *foldr (:) ] xs ≡ xs*

{41}------------------------------------------------

*foldl :: (a → b → a) → a → [b] → a*

*foldl op i ] = i*

*foldl op i (x : xs) = foldl op (i ' op' x) xs*

*flip f x y = f y x*

*revcons = flip (:)*

*reverse = foldl revcons ]*

{42}------------------------------------------------

## ***Ordre d'évaluation***

Choix principal: évaluer les arguments avant ou après l'appel

CBV = avant *appel par valeur*

CBN = après *appel par nom*

*let  $x = f 0$  in  $g x$* 

où  $g$  pourrait être  $g x = x + x$ 

ou au contraire  $g x = 1$ 

CBV:  $x$  se réfère à la valeur du calcul nommé  $x$ 

CBN:  $x$  se réfère au calcul nommé  $x$ 

{43}------------------------------------------------

Un même *identificateur* peut désigner plusieurs choses

Une *déclaration* donne un sens à un identificateur

La *portée* d'une déclaration = le région du programme où l'identificateur réfère à cette déclaration

À l'inverse, les règles de portée définissent pour chaque usage d'une variable, à quelle déclaration il se réfère

Chap. 5.3 de Sethi

{44}------------------------------------------------

## ***À quoi se réfère une variable***

```
x = 3
f y = x + y + z
somme y = let x = 5
            z = 10
            in f y
z = 0
produit a = b * f a
```

{45}------------------------------------------------

## ***Portée statique***

La *portée* et dite *statique* ou *lexicale* si elle est délimitée textuellement

La déclaration correspondant à un usage de variable est la déclaration précédente la plus *proche* dans le texte

Plusieurs déclarations d'un même identificateur peuvent être actives

let *double*  $o x = o \ x \ x$ 

 $f = \text{double} (+)$ 

 $g = \text{double} (*)$ 

 $o = \lambda o \rightarrow o$ 

in  $f \ 3 + g \ 4$ 

{46}------------------------------------------------

# ***Les droits fondamentaux des variables***

Dans une expression  $e$  on dit qu'une variable  $x$  est *libre* si elle est utilisée sans être définie par  $e$ .

| Expression                          | Variables libres    |
|-------------------------------------|---------------------|
| $map (\lambda x \rightarrow x + y)$ | $\{ map, y, (+) \}$ |
| $(x + y, \lambda z \rightarrow z)$  | $\{ x, y, (+) \}$   |
| $(x + y, \lambda x \rightarrow x)$  | $\{ x, y, (+) \}$   |

Le *renommage- $\alpha$*  n'affecte pas les variables libres

{47}------------------------------------------------

## ***Portée dynamique***

La *portée* est dite *dynamique* si elle est délimitée temporellement

La déclaration correspondant à un usage de variable est la plus *récente* déclaration du même identificateur encore active:

```
zoom = 2
```

```
f x = x * zoom
```

```
g n = (let zoom = 10 in f n) + f (n + 1)
```

Un même usage de variable peut donc référer à différentes déclarations à différents moments

{48}------------------------------------------------

## ***Propriétés de la portée dynamique***

Accès direct aux variables “locales” de la fonction appelante!

Problème de *capture de nom*:

```
transX (x, vs)  
= map (\(a,b) -> (a + x, b)) vs
```

Le choix des identificateurs a de l'importance: pas de renommage- $\alpha$ !

En Emacs Lisp, on utilise une convention {*pkg*}-{*name*}

Pas de currying:

```
let f = \x -> \y -> x + y in f 1 2
```

En fait, plus généralement, pas de fermetures

{49}------------------------------------------------

## ***Pourquoi portée dynamique***

```
let dest = stdout -- envoyer à stdout par défaut
    myprint x = write dest (show x)
in ...
    let dest = open "out" in myprint foo
```

Passage implicite d'arguments qui changent rarement

Implantation naïve dans un interpréteur

{50}------------------------------------------------

## ***Pourquoi portée lexicale***

Liberté de choix des identificateurs

Permet l'analyse statique (automatique ou humaine)

⇒ Mène à du code plus efficace

*let  $x = 3$  in `foo 0 + x`*

Est-ce correct de remplacer  $x$  par 3 ?

Est-ce correct ensuite d'éliminer la variable  $x$  ?

Fermetures, types, ordre d'évaluation

{51}------------------------------------------------

# ***Fermetures***

 $\lambda x \rightarrow o x x$  a besoin d'un contexte qui défini  $o$ 

Une fermeture associe une fonction à son environnement:  $\lambda^E x \rightarrow e$ 

On distingue entre les expressions  $\lambda x \rightarrow e$  et les valeurs  $\lambda^E x \rightarrow e$ 

$$\begin{aligned} (E; \lambda x \rightarrow e) & \rightsquigarrow (E; \lambda^E x \rightarrow e) \\ (E_2; (\lambda^{E_1} x \rightarrow e_1) e_2) & \rightsquigarrow (E_1, x \mapsto e_2; e_1) \end{aligned}$$

Seules les variables *libres* dans  $e$  sont nécessaires dans  $E$ 

{52}------------------------------------------------

# ***Fermetures comme objets***

Les fermetures sont des *données*:

```
mkpair a b = \f -> if f then a else b  
fst p = p true  
snd p = p false
```

La fermeture “capture” les variables *libres* (ici, *a* et *b*)

Représentation en mémoire très raisonnable

{53}------------------------------------------------

- • Variable: accepte tout et le lie à la variable
- • Filtre spécial \_: accepte tout, ne lie rien
- • Constante: accepte seulement une value de la bonne forme et seulement si les sous-éléments sont acceptés par les sous-filtres
- • Garde: expression booléenne quelconque
- • Filtre-OU:  $(f_1 | f_2 | f_3)$  accepte une valeur ssi elle est acceptée par  $f_1$ ,  $f_2$ , ou  $f_3$  et lie les mêmes variables
- • Filtre-AS:  $(x \text{ as } f)$  comme  $f$  mais en plus lie la valeur à  $x$
- • Filtres répétés: par exemple  $(x, x)$

{54}------------------------------------------------

## ***Exemple de filtre***

*merge* ::  $\text{Ord} \alpha \Rightarrow ([\alpha], [\alpha]) \rightarrow [\alpha]$ 

*merge*  $((xs, [])|([], xs)) = xs$ 

*merge*  $(a @ (x : xs), b @ (y : ys))$ 

|  $x \leq y = x : \text{merge} (xs, b)$ 

| otherwise =  $y : \text{merge} (a, ys)$ 

{55}------------------------------------------------

## ***Exemple de filtre, le retour***

*merge :: Ord  $\alpha \Rightarrow [\alpha] \rightarrow [\alpha] \rightarrow [\alpha]$* 

*merge  $xs ] = xs$* 

*merge ]  $xs = xs$* 

*merge  $(x : xs) (b @ (y : -)) \mid x \leq y = x : \text{merge } xs b$* 

*merge a  $(y : ys) = y : \text{merge a } ys$* 

{56}------------------------------------------------

# Structures de données infinies

*zipWith* ::  $(\alpha \rightarrow \beta \rightarrow \gamma) \rightarrow [\alpha] \rightarrow [\beta] \rightarrow [\gamma]$ 

*zipWith*  $f$   $xs_1$   $xs_2$  = *map* (*uncurry*  $f$ ) (*zip*  $xs_1$   $xs_2$ )

*zipWith*  $f$   $(x : xs)$   $(y : ys)$  =  $f$   $x y$  : *zipWith*  $f$   $xs$   $ys$ 

*zipWith*  $f$  \_\_ = ]

*ones* = 1 : *ones*

*numbers* = 0 : *zipWith* (+) *ones numbers*

*numbers*  $\equiv$   $[0, 1, 2, 3, 4, \dots]$ 

{57}------------------------------------------------

# Sémantique statique de STLC

$$\Gamma, x: \tau \vdash x : \tau$$

$$\frac{\Gamma \vdash e_1 : \alpha \rightarrow \beta \quad \Gamma \vdash e_2 : \alpha}{\Gamma \vdash e_1 e_2 : \beta}$$

$$\frac{\Gamma, x: \tau_1 \vdash e : \tau_2}{\Gamma \vdash \lambda x: \tau_1 \rightarrow e : \tau_1 \rightarrow \tau_2}$$

$$\Gamma \vdash n : \text{Int} \quad \Gamma \vdash (+) : \text{Int} \rightarrow \text{Int} \rightarrow \text{Int}$$

{58}------------------------------------------------

# ***Types, méthodes formelles, vérification***

## Vérification $\neq$ Tests

Méthodes formelles:

- • Logique de Hoare: lourd, coûteux, Sisyphe
- • Vérification de modèle: plus léger, plus limité, pas toujours formel
- • Génération automatique de code: bugs dans la spec?
- • Types: très légers, très limités, très formels

Seuls les types sont utilisés à grande échelle

Hardware en avance sur le software

{59}------------------------------------------------

# ***Polymorphisme en $\lambda$ -calcul***

Le  $\lambda$ -calcul typé avec polymorphisme s'appelle *System F*

Cœur des langages OCaml/Haskell (en théorie et en pratique)

$$e ::= c \mid x \mid \lambda x : \tau \rightarrow e \mid e_1 e_2 \mid \Lambda t \rightarrow e \mid e[\tau]$$
$$\tau ::= \text{Int} \mid \tau_1 \rightarrow \tau_2 \mid t \mid \forall t.\tau$$

La fonction identité est en fait traduite comme suit:

$$id :: \forall \alpha.\alpha \rightarrow \alpha$$

$$id = \Lambda \alpha \rightarrow \lambda x : \alpha \rightarrow x$$

$$\text{réponse} = id[\text{Int}] 42$$

Inventé en 1972/1974 par Girard/Reynolds

{60}------------------------------------------------

# Sémantique statique de System F

$$\Gamma, x:\tau \vdash x:\tau$$

$$\frac{\Gamma \vdash e_1 : \alpha \rightarrow \beta \quad \Gamma \vdash e_2 : \alpha}{\Gamma \vdash e_1 e_2 : \beta}$$

$$\frac{\Gamma, x:\tau_1 \vdash e : \tau_2}{\Gamma \vdash \lambda x:\tau_1 \rightarrow e : \tau_1 \rightarrow \tau_2}$$

$$\frac{\Gamma \vdash e : \tau}{\Gamma \vdash \Lambda t \rightarrow e : \forall t.\tau}$$

$$\frac{\Gamma \vdash e : \forall t.\tau_1}{\Gamma \vdash e[\tau_2] : \tau_1[\tau_2/t]}$$

{61}------------------------------------------------

Intime connection entre logique et langages de programmation

$$\frac{\Gamma \vdash e_1 : \alpha \rightarrow \beta \quad \Gamma \vdash e_2 : \alpha}{\Gamma \vdash e_1 e_2 : \beta} \quad \text{vs} \quad \frac{P_1 \Rightarrow P_2 \quad P_1}{P_2}$$

La règle de typage de l'application correspond au *modus ponens*

La  $\beta$ -réduction correspond au *cut-elimination*

Type = Proposition; Programme = Preuve

$$\frac{\Gamma \vdash e : \forall t. \tau_2}{\Gamma \vdash e[\tau_1] : \tau_2[\tau_1/t]} \quad \text{vs} \quad \frac{\forall x. P}{P[e/x]}$$

Il n'existe pas de fonction de type  $\forall t_1, t_2. t_1 \rightarrow t_2$ 

{62}------------------------------------------------

Comment utiliser la récursion avec des fonctions anonymes?

```
fact' fact 0 = 1
fact' fact n = n * fact (n - 1)
fact = fact' fact
```

Il semble qu'on a seulement repoussé le problème.

Sauf que *fact'* n'a pas besoin de *fact* mais seulement de *fact'*:

```
fact' fact' 0 = 1
fact' fact' n = n * fact' fact' (n - 1)
fact = fact' fact'
```

Maintenant, on a un problème de *type*.

{63}------------------------------------------------

Programmation orientée objet en Haskell

Cousin des *interfaces* de Java:

```
class Drawable a where  
  draw :: Display → a → IO ()
```

Spécifie les méthodes que les instances doivent fournir

Peut fournir des implémentation par défaut

```
draw :: Drawable a ⇒ Display → a → IO ()
```

{64}------------------------------------------------

## ***Instances de classes de type***

Les instances sont définies séparément du type correspondant:

```
instance Drawable Square where  
  draw :: Display → Square → IO ()  
  draw s d = ...
```

```
instance Drawable Circle where  
  draw :: Display → Circle → IO ()  
  draw c d = ...
```

On peut donc les définir longtemps après avoir défini *Square*

{65}------------------------------------------------

## ***Exemple: listes numériques***

```
instance Num a => Num [a] where  
  x + y = zipWith (+) x y  
  x * y = zipWith (*) x y  
  negate x = map negate x  
  signum x = map signum x  
  abs     x = map abs x  
  fromInteger n = nlist  
    where nlist = fromInteger n : nlist
```

et ainsi:

$$[1, 2, 3] + 6 \implies [7, 8, 9]$$

$$6 - [[1, 2, 3], [42, 43]] \implies [[5, 4, 3], [-36, -37]]$$

{66}------------------------------------------------

# ***Contraintes sur les types***

Les classes sont des contraintes sur les types

```
dist :: (Ord a, Num a) => a -> a -> a
```

```
dist x y = if x > y then x - y else y - x
```

Une classe de type peut hériter d'un (ou plusieurs) autres

```
class (Ord a, Num a) => OrdNum a where  
...
```

alors

```
dist :: OrdNum a => a -> a -> a
```

```
dist x y = if x > y then x - y else y - x
```

{67}------------------------------------------------

# ***Contraintes sur des types “impropres”***

Int et Maybe Int sont des *proper types*

Maybe est un *constructeur de type*: sorte de fonction sur les types

Les classes de types se généralisent aux *constructor classes*

```
class Functor f where
  fmap :: (a -> b) -> f a -> f b
```

```
instance Functor [] where
  fmap = map
```

```
instance Functor Maybe where
  fmap f Nothing = Nothing
  fmap f (Just x) = Just (f x)
```

{68}------------------------------------------------

# ***Inférence et polymorphisme***

Quelques cas intéressants:

```
let f x = f (x + 1) in f :: ??
```

```
let f x = "help me" in f :: ??
```

```
let f x = x + 5 in f * 2:: ??
```

```
let f x = x (x + 1) in f :: ??
```

{69}------------------------------------------------

## ***Concepts: Syntaxe***

- • Analyse lexicale, analyse syntaxique
- • Backus-Naur Form
- • Arbre de syntaxe abstraite
- • Infixe/postfixe/préfixe
- • Sucre syntaxique
- • Notation sans sémantique

{70}------------------------------------------------

# ***Concepts: Types***

- • Types primitifs
- • Types produits
- • Types somme
- • Types récursifs
- • Types paramétriques
- • Interfaces, classes, signatures, contraintes
- • Inférence de types
- • Égalité

{71}------------------------------------------------

# ***Concepts: Expressions***

- • Définitions locales
- • Expressions conditionnelles
- • Construction
- • Filtrage
- • Récursion

{72}------------------------------------------------

# ***Concepts: Fonctions et variables***

- • Variables locales, portée
- • Évaluation CBV, CBN, paresseuse
- • Fonctions d'ordre supérieur
- • Currying, fermetures

{73}------------------------------------------------

# ***Concepts manquants***

- • Effets de bord, mutation
- • Non-déterminisme
- • Gestion mémoire
- • Pointeurs, références
- • Modularité, abstraction de donnée