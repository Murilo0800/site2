from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import quote


PORT = 8000
SITE_URL = f"http://localhost:{PORT}"

GAMES = [
    {
        "name": "Netlands",
        "creator": "Meu jogo",
        "genre": "Aventura / Mundo aberto",
        "description": "Explore Netlands, complete desafios e descubra novas areas.",
        "url": "https://coloque-aqui-o-link-do-netlands.com",
        "featured": True,
    },
    {
        "name": "Jogo da Sala 1",
        "creator": "Colega 1",
        "genre": "Plataforma",
        "description": "Espaco reservado para o primeiro jogo criado pela sala.",
        "url": "#",
        "featured": False,
    },
    {
        "name": "Jogo da Sala 2",
        "creator": "Colega 2",
        "genre": "Corrida",
        "description": "Espaco reservado para o segundo jogo criado pela sala.",
        "url": "#",
        "featured": False,
    },
    {
        "name": "Jogo da Sala 3",
        "creator": "Colega 3",
        "genre": "Puzzle",
        "description": "Espaco reservado para o terceiro jogo criado pela sala.",
        "url": "#",
        "featured": False,
    },
    {
        "name": "Jogo da Sala 4",
        "creator": "Colega 4",
        "genre": "Acao",
        "description": "Espaco reservado para o quarto jogo criado pela sala.",
        "url": "#",
        "featured": False,
    },
    {
        "name": "Jogo da Sala 5",
        "creator": "Colega 5",
        "genre": "Arcade",
        "description": "Espaco reservado para o quinto jogo criado pela sala.",
        "url": "#",
        "featured": False,
    },
]


def game_card(game, index):
    name = game["name"]
    creator = game["creator"]
    genre = game["genre"]
    description = game["description"]
    url = game["url"]
    badge = "Destaque" if game["featured"] else f"Fase {index}"
    button = "Jogar agora" if url != "#" else "Link em breve"
    disabled_class = " disabled" if url == "#" else ""

    return f"""
    <article class="game-card" data-game="{index}">
        <div class="game-top">
            <span class="badge">{badge}</span>
            <span class="xp">+{index * 120} XP</span>
        </div>
        <h3>{name}</h3>
        <p class="creator">{creator} | {genre}</p>
        <p>{description}</p>
        <a class="play-button{disabled_class}" href="{url}" target="_blank">{button}</a>
    </article>
    """


def ad_card(game, index):
    name = game["name"]
    description = game["description"]

    return f"""
    <div class="ad-slide">
        <span>Propaganda #{index}</span>
        <strong>{name}</strong>
        <p>{description}</p>
    </div>
    """


def render_page():
    qr_url = "https://api.qrserver.com/v1/create-qr-code/?size=180x180&data=" + quote(SITE_URL)
    netlands_url = GAMES[0]["url"]
    cards = "\n".join(game_card(game, index) for index, game in enumerate(GAMES, start=1))
    ads = "\n".join(ad_card(game, index) for index, game in enumerate(GAMES, start=1))
    total_games = len(GAMES)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Netlands Arcade</title>
    <style>
        :root {{
            --bg: #10131f;
            --panel: #181d2f;
            --panel-2: #202741;
            --text: #f7fbff;
            --muted: #b8c2d6;
            --cyan: #37d7ff;
            --lime: #b5f44a;
            --pink: #ff4f9a;
            --gold: #ffd166;
            --shadow: 0 18px 50px rgba(0, 0, 0, 0.35);
        }}

        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            background:
                radial-gradient(circle at top left, rgba(55, 215, 255, 0.18), transparent 32rem),
                radial-gradient(circle at top right, rgba(255, 79, 154, 0.16), transparent 30rem),
                var(--bg);
            color: var(--text);
        }}

        a {{
            color: inherit;
        }}

        .page {{
            width: min(1180px, calc(100% - 32px));
            margin: 0 auto;
        }}

        header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 16px;
            padding: 24px 0;
        }}

        .brand {{
            display: flex;
            align-items: center;
            gap: 12px;
            font-weight: 800;
            letter-spacing: 0;
        }}

        .logo {{
            display: grid;
            place-items: center;
            width: 44px;
            height: 44px;
            border: 2px solid var(--cyan);
            border-radius: 8px;
            background: #0c1120;
            box-shadow: 0 0 24px rgba(55, 215, 255, 0.35);
        }}

        nav {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            justify-content: flex-end;
        }}

        nav a {{
            text-decoration: none;
            color: var(--muted);
            font-weight: 700;
            padding: 10px 12px;
            border-radius: 8px;
        }}

        nav a:hover {{
            color: var(--text);
            background: rgba(255, 255, 255, 0.08);
        }}

        .hero {{
            min-height: 470px;
            display: grid;
            grid-template-columns: 1.1fr 0.9fr;
            align-items: center;
            gap: 28px;
            padding: 36px 0 18px;
        }}

        .hero h1 {{
            margin: 0;
            font-size: clamp(2.3rem, 7vw, 5.6rem);
            line-height: 0.94;
            letter-spacing: 0;
        }}

        .hero p {{
            max-width: 660px;
            color: var(--muted);
            font-size: 1.1rem;
            line-height: 1.6;
        }}

        .hero-actions {{
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 24px;
        }}

        .primary, .secondary, .play-button {{
            border: 0;
            border-radius: 8px;
            padding: 13px 18px;
            font-weight: 800;
            text-decoration: none;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            min-height: 46px;
        }}

        .primary {{
            background: var(--lime);
            color: #151515;
        }}

        .secondary {{
            background: transparent;
            color: var(--text);
            border: 1px solid rgba(255, 255, 255, 0.22);
        }}

        .score-panel {{
            background: linear-gradient(145deg, var(--panel), var(--panel-2));
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 8px;
            padding: 22px;
            box-shadow: var(--shadow);
        }}

        .score-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
        }}

        .score-box {{
            min-height: 110px;
            padding: 16px;
            background: rgba(255, 255, 255, 0.07);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
        }}

        .score-box strong {{
            display: block;
            font-size: 2rem;
            color: var(--gold);
        }}

        .section-title {{
            margin: 28px 0 14px;
            display: flex;
            justify-content: space-between;
            align-items: end;
            gap: 16px;
        }}

        .section-title h2 {{
            margin: 0;
            font-size: 2rem;
        }}

        .section-title p {{
            margin: 0;
            color: var(--muted);
        }}

        .ads {{
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.14);
            background: #0c1120;
            border-radius: 8px;
            margin: 8px 0 30px;
        }}

        .ad-track {{
            display: flex;
            width: max-content;
            animation: slide 24s linear infinite;
        }}

        .ad-slide {{
            width: 300px;
            min-height: 128px;
            padding: 16px;
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .ad-slide span {{
            color: var(--cyan);
            font-size: 0.83rem;
            font-weight: 800;
        }}

        .ad-slide strong {{
            display: block;
            margin-top: 8px;
            font-size: 1.2rem;
        }}

        .ad-slide p {{
            color: var(--muted);
            margin-bottom: 0;
        }}

        @keyframes slide {{
            from {{ transform: translateX(0); }}
            to {{ transform: translateX(-50%); }}
        }}

        .games {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
            margin-bottom: 34px;
        }}

        .game-card {{
            background: rgba(24, 29, 47, 0.96);
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 8px;
            padding: 18px;
            min-height: 270px;
            display: flex;
            flex-direction: column;
            transition: transform 0.18s ease, border-color 0.18s ease;
        }}

        .game-card:hover {{
            transform: translateY(-6px);
            border-color: var(--cyan);
        }}

        .game-top {{
            display: flex;
            justify-content: space-between;
            gap: 10px;
            align-items: center;
        }}

        .badge, .xp {{
            font-size: 0.78rem;
            font-weight: 800;
            border-radius: 999px;
            padding: 7px 10px;
        }}

        .badge {{
            background: rgba(55, 215, 255, 0.16);
            color: var(--cyan);
        }}

        .xp {{
            background: rgba(255, 209, 102, 0.15);
            color: var(--gold);
        }}

        .game-card h3 {{
            margin: 18px 0 6px;
            font-size: 1.35rem;
        }}

        .creator {{
            color: var(--lime);
            font-weight: 800;
        }}

        .game-card p {{
            color: var(--muted);
            line-height: 1.45;
        }}

        .play-button {{
            margin-top: auto;
            background: var(--pink);
            color: white;
        }}

        .play-button.disabled {{
            background: rgba(255, 255, 255, 0.14);
            color: var(--muted);
            pointer-events: none;
        }}

        .qr-section {{
            display: grid;
            grid-template-columns: 1fr auto;
            gap: 20px;
            align-items: center;
            background: #f7fbff;
            color: #10131f;
            border-radius: 8px;
            padding: 22px;
            margin: 12px 0 40px;
        }}

        .qr-section h2 {{
            margin: 0 0 8px;
        }}

        .qr-section p {{
            margin: 0;
            color: #4b5875;
        }}

        .qr-section img {{
            width: 180px;
            height: 180px;
            border-radius: 8px;
            border: 8px solid white;
        }}

        footer {{
            color: var(--muted);
            text-align: center;
            padding: 18px 0 30px;
        }}

        @media (max-width: 860px) {{
            header, .hero, .qr-section {{
                grid-template-columns: 1fr;
            }}

            header {{
                align-items: flex-start;
                flex-direction: column;
            }}

            nav {{
                justify-content: flex-start;
            }}

            .games {{
                grid-template-columns: repeat(2, 1fr);
            }}

            .qr-section img {{
                justify-self: start;
            }}
        }}

        @media (max-width: 620px) {{
            .page {{
                width: min(100% - 22px, 1180px);
            }}

            .hero {{
                min-height: auto;
                padding-top: 16px;
            }}

            .hero-actions, .section-title {{
                align-items: stretch;
                flex-direction: column;
            }}

            .primary, .secondary {{
                width: 100%;
            }}

            .score-grid, .games {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="page">
        <header>
            <div class="brand">
                <div class="logo">NL</div>
                <span>Netlands Arcade</span>
            </div>
            <nav>
                <a href="#jogos">Jogos</a>
                <a href="#propagandas">Propagandas</a>
                <a href="#qrcode">QR Code</a>
            </nav>
        </header>

        <main>
            <section class="hero">
                <div>
                    <h1>Netlands Arcade</h1>
                    <p>Um portal gamificado para divulgar seu jogo Netlands e mais cinco jogos criados pela sala. Os cards, propagandas e links podem ser editados direto no arquivo Python.</p>
                    <div class="hero-actions">
                        <a class="primary" href="#jogos">Ver jogos</a>
                        <a class="secondary" href="{netlands_url}" target="_blank">Abrir Netlands</a>
                    </div>
                </div>
                <aside class="score-panel">
                    <div class="score-grid">
                        <div class="score-box">
                            <strong>{total_games}</strong>
                            <span>Jogos no portal</span>
                        </div>
                        <div class="score-box">
                            <strong>720</strong>
                            <span>XP total</span>
                        </div>
                        <div class="score-box">
                            <strong>6</strong>
                            <span>Missoes</span>
                        </div>
                        <div class="score-box">
                            <strong>1</strong>
                            <span>Jogo em destaque</span>
                        </div>
                    </div>
                </aside>
            </section>

            <section id="propagandas">
                <div class="section-title">
                    <div>
                        <h2>Propagandas dos Jogos</h2>
                        <p>Banner dinamico com chamadas dos jogos disponiveis no site.</p>
                    </div>
                </div>
                <div class="ads">
                    <div class="ad-track">
                        {ads}
                        {ads}
                    </div>
                </div>
            </section>

            <section id="jogos">
                <div class="section-title">
                    <div>
                        <h2>Catalogo de Jogos</h2>
                        <p>Clique nos jogos liberados para abrir em uma nova aba.</p>
                    </div>
                </div>
                <div class="games">
                    {cards}
                </div>
            </section>

            <section class="qr-section" id="qrcode">
                <div>
                    <h2>QR Code do Site</h2>
                    <p>Rode o arquivo Python, deixe o servidor aberto e escaneie o QR Code para acessar. Em outro celular na mesma rede, troque localhost pelo IP do computador.</p>
                </div>
                <img src="{qr_url}" alt="QR Code para acessar o site">
            </section>
        </main>

        <footer>
            Feito em Python para apresentar Netlands e os jogos da sala.
        </footer>
    </div>
</body>
</html>"""


class SiteHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(render_page().encode("utf-8"))

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), SiteHandler)
    print(f"Site rodando em {SITE_URL}")
    print("Pressione Ctrl+C para parar.")
    server.serve_forever()
