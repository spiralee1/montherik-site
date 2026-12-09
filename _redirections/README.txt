Redirections — ce que GitHub Pages permet, et ce qu'il ne permet pas.

GitHub Pages sert des fichiers statiques : il ne sait pas répondre 301 ou 302.
On ne peut donc pas rediriger côté serveur sans passer par Cloudflare.

Ce qui est en place à la place :
  · https://montherik.com/index.html répond 200, et sa balise canonical désigne
    https://montherik.com/ : les moteurs comprennent que c'est la même page.
  · /pharmacaisse.html, /dd-spirity.html et les deux pages « android/terrain »
    sont des redirections par meta-refresh + canonical + noindex.
  · www.montherik.com redirige en 301 vers la racine (fait par GitHub).

Ce qui reste possible, si vous le voulez plus tard, SANS toucher aux DNS :
une règle de redirection dans Cloudflare (Rules → Redirect Rules) pour passer
/index.html vers /. Ce n'est pas nécessaire : le canonical fait le travail.
