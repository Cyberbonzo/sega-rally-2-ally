# SEGA Rally 2 no ROG Ally

Perfil de referência para jogar Nico SR2 com o Proton 11.0 no Bazzite. Use sua própria cópia de srally2.zip com o [projeto original](https://github.com/snicolast/SegaRally2Native). Compile no Windows e copie para o Ally o executável e as pastas de dados e recursos da mesma revisão. Adicione o executável à biblioteca Steam como jogo não Steam e selecione o Proton nas propriedades de compatibilidade. Antes de substituir uma compilação existente, faça uma cópia das pastas save e achievements e preserve o atalho e o prefixo Proton utilizados.

## Aviso de atualização no jogo

Na adaptação do Ally, **Options > Display > Updates > Check for Updates** controla o aviso. A verificação fica ligada por padrão nas duas edições. Na abertura pela Steam, o atalho compara a revisão instalada com a do projeto no GitHub. Quando elas diferem, o jogo mostra **Update Available** com a revisão disponível.

Para reproduzir na revisão `70fe3062`, aplique `git apply game-update-notice.patch` à árvore oficial e recompile com sua própria ROM. A instalação descrita aqui usa `check-update.py` e `jogar.sh` ao lado de `install-verification.json`, cujo campo `executable_commit` identifica a revisão oficial compilada. Ao compilar uma revisão futura, confira a aplicação do patch e atualize esse campo. A consulta usa o Python e o curl do Bazzite. Uma falha de rede permite que o jogo abra normalmente.

## Atualização de 01/12/2026 — 0f472d0f

A revisão passou nos 14 testes de compilação. A instalação no Ally foi conferida por SHA-256 para os 313 arquivos do jogo. As pastas de progresso e configurações foram copiadas antes da troca.

PC Edition e Arcade Original guardam a proporção da tela separadamente. Para usar widescreen no Arcade Original, selecione 16:9 nesse perfil. Na instalação testada foi preciso trocar apenas a proporção na seção `[arcade]` de `save/settings.ini`, com o jogo fechado. Depois de reabrir pela Steam, a corrida em Desert preencheu a tela de 1920×1080, com o Ford Escort WRC a 227 km/h. A tabela de estatísticas e os desbloqueios anteriores foram conferidos depois do teste.

O atalho direto pelo Proton abre o executável. O projeto publica as notícias em `news.txt` e delega a verificação de atualizações ao NicoLauncher.

[Notas desta revisão](https://github.com/snicolast/SegaRally2Native/blob/0f472d0f538bcd3ae137b147c1b64d9325a5210a/news.txt)

## Atualização de 22/11/2026 — 02345688

A instalação passou da revisão fe744af0 para 02345688. O **SELECT CAR** agora tem os oito carros do arcade: o Toyota Celica e o Lancia Delta, escondidos na ROM, entraram na fileira em V, quatro de cada lado, na PC Edition e na Arcade Original. Entrou um **formato de telemetria OGS-TS** ao lado do formato DiRT Rally (OPTIONS > EXPERIENCE > EXPERIMENTAL). A pista **FOREST** ganhou co-piloto, tempos próprios na Practice e as extensões de tempo nas placas CHECK POINT. Duas correções visuais: a caixa no canto da imagem START!! a partir da segunda corrida e os textos herdados de Star Wars Trilogy e Lost World, que saíram. O jogo não verifica mais atualizações sozinho.

No Ally, o atalho abriu em 1920×1080 com 5/14 conquistas, Very Easy, Special e km/h preservados; rodei o Deserto com o Lancia Stratos (227 km/h) e a opção TELEMETRY FORMAT aparece na tela de EXPERIENCE. A instalação foi conferida por SHA-256 (261 arquivos): 10 substituídos, 4 removidos e os 48 arquivos de save e configuração preservados. Os 14 testes passaram.

[Notas oficiais da revisão](https://github.com/snicolast/SegaRally2Native/blob/02345688270b7da4ffad013c8e3fd9c962198111/news.txt)
## Atualização de 21/11/2026 — fe744af0

A instalação passou da revisão 5b9b81e8 para fe744af0 do Nico SR2. A quinta pista de Practice, Forest, é um protótipo recuperado da ROM. A revisão corrige sombras e iluminação nessa pista, marcas dos pneus e efeitos de fogo e luz. A vibração acompanha piso, derrapagens e aterrissagens. O menu permite ampliar a distância de objetos até 250 m, mudar a posição do HUD e ativar telemetria UDP experimental. O projeto acrescentou FXAA nas GPUs sem DLSS e reduziu o custo da oclusão ambiente.

No Ally, o atalho existente abriu em 1920×1080. O menu mostrou Very Easy, Special, km/h e 5/14 conquistas. Testei a largada em Forest com o Ford Escort WRC. A instalação foi conferida por SHA-256 (258 arquivos), com os 48 arquivos de save e configuração e os três arquivos de conquistas preservados durante a atualização. Os 14 testes da compilação passaram. O antisserrilhamento do perfil do jogador estava desligado e foi mantido assim. A corrida de teste cobriu a largada.

[Notas oficiais da revisão](https://github.com/snicolast/SegaRally2Native/blob/fe744af080afdb449cc4b35cce308b05237eb40a/news.txt)

## Revisão 70fe3062 no Ally

O SEGA Rally 2 Native foi compilado com o aviso de atualização local e testado pelo seletor da SEGA Rally Collection. Os 16 testes passaram. A instalação validou 314 arquivos e preservou os 60 arquivos em save e os três em achievements. Na largada de Desert, o Ford Escort WRC automático acelerou com RT e o painel mostrou 55 km/h. A abertura já não mostrou o aviso da revisão instalada.

A edição PC ganhou modo foto pelo clique no analógico direito, F8 ou menu de pausa. A tela dividida para dois jogadores é experimental. A revisão também ajusta a visibilidade dos rivais nas laterais, o volume da música no menu e a localização dos saves ao iniciar de outra pasta. Os testes no Ally cobriram o modo Arcade individual.

[Notas oficiais](https://github.com/snicolast/SegaRally2Native/blob/70fe3062ae0f547287e7651f0da0c91d6720d869/news.txt)
