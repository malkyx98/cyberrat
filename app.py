import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Neon Deflector", layout="wide")

st.markdown("""
    <style>
    [data-testid="stHeader"], [data-testid="stSidebar"], #MainMenu {display: none;}
    .block-container { padding: 0 !important; margin: 0 !important; background: #000 !important; height: 100vh !important; }
    iframe { border: none !important; width: 100vw !important; height: 100vh !important; }
    </style>
    """, unsafe_allow_html=True)

game_code = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700&display=swap');
        body, html { margin: 0; padding: 0; width: 100%; height: 100%; overflow: hidden; background: #000; font-family: 'Orbitron', sans-serif; }
        canvas { display: block; touch-action: none; }
        #ui {
            position: absolute; top: 20px; width: 100%; text-align: center;
            color: #0ff; font-size: 24px; pointer-events: none; text-shadow: 0 0 10px #0ff;
        }
        #overlay {
            position: absolute; inset: 0; background: rgba(0,0,0,0.85);
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            z-index: 100; color: #fff; text-align: center;
        }
        .btn {
            background: #0ff; color: #000; border: none; padding: 15px 40px;
            font-size: 20px; font-family: 'Orbitron'; cursor: pointer; margin-top: 20px;
            box-shadow: 0 0 20px #0ff;
        }
    </style>
</head>
<body>
    <div id="ui">SCORE: <span id="score">0</span> / 10</div>
    <div id="overlay">
        <h1 id="status">NEON DEFLECTOR</h1>
        <p id="subtext">Don't let the ball drop.</p>
        <button class="btn" onclick="resetGame()">START</button>
    </div>
    <canvas id="canvas"></canvas>

    <script>
        const canvas = document.getElementById('canvas');
        const ctx = canvas.getContext('2d');
        const scoreEl = document.getElementById('score');
        const statusEl = document.getElementById('status');
        const subtextEl = document.getElementById('subtext');
        const overlay = document.getElementById('overlay');

        let score = 0;
        let gameActive = false;
        
        let ball = { x: 0, y: 0, dx: 0, dy: 0, radius: 10 };
        let paddle = { x: 0, y: 0, w: 100, h: 15 };

        function resize() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
            paddle.y = canvas.height - 60;
            if(!gameActive) {
                ball.x = canvas.width / 2;
                ball.y = canvas.height / 2;
            }
        }

        window.addEventListener('resize', resize);
        resize();

        function resetGame() {
            score = 0;
            scoreEl.innerText = score;
            ball.x = canvas.width / 2;
            ball.y = canvas.height / 3;
            ball.dx = (Math.random() - 0.5) * 8;
            ball.dy = 5;
            gameActive = true;
            overlay.style.display = 'none';
        }

        function gameOver(win) {
            gameActive = false;
            overlay.style.display = 'flex';
            if(win) {
                statusEl.innerText = "YOU WIN!";
                statusEl.style.color = "#0f0";
                subtextEl.innerText = "The neon flows through you.";
            } else {
                statusEl.innerText = "GAME OVER";
                statusEl.style.color = "#f00";
                subtextEl.innerText = "The ball escaped the void.";
            }
        }

        function update() {
            if(!gameActive) return;

            ball.x += ball.dx;
            ball.y += ball.dy;

            // Walls
            if(ball.x + ball.radius > canvas.width || ball.x - ball.radius < 0) ball.dx *= -1;
            
            // Ceiling (Score)
            if(ball.y - ball.radius < 0) {
                ball.dy *= -1;
                score++;
                scoreEl.innerText = score;
                ball.dx *= 1.1; // Speed up
                ball.dy *= 1.1;
                if(score >= 10) gameOver(true);
            }

            // Paddle Collision
            if(ball.y + ball.radius > paddle.y && 
               ball.x > paddle.x - paddle.w/2 && 
               ball.x < paddle.x + paddle.w/2) {
                ball.dy *= -1;
                ball.y = paddle.y - ball.radius; // Prevent sticking
            }

            // Floor (Loss)
            if(ball.y > canvas.height) {
                gameOver(false);
            }
        }

        function draw() {
            ctx.fillStyle = 'rgba(0,0,0,0.2)';
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            if(gameActive) {
                // Ball
                ctx.fillStyle = '#0ff';
                ctx.shadowBlur = 15;
                ctx.shadowColor = '#0ff';
                ctx.beginPath();
                ctx.arc(ball.x, ball.y, ball.radius, 0, Math.PI * 2);
                ctx.fill();

                // Paddle
                ctx.fillStyle = '#f0f';
                ctx.shadowColor = '#f0f';
                ctx.fillRect(paddle.x - paddle.w/2, paddle.y, paddle.w, paddle.h);
                ctx.shadowBlur = 0;
            }
        }

        function move(e) {
            const x = e.touches ? e.touches[0].clientX : e.clientX;
            paddle.x = x;
        }

        window.addEventListener('mousemove', move);
        window.addEventListener('touchmove', move);

        function loop() {
            update();
            draw();
            requestAnimationFrame(loop);
        }
        loop();
    </script>
</body>
</html>
"""

components.html(game_code, height=1000)