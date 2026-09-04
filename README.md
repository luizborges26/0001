
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>O Enigma do Castelo nas Nuvens</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: 'Arial', sans-serif;
            background: linear-gradient(135deg, #1e1b4b, #312e81, #4338ca);
            color: #ffffff;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            text-align: center;
        }

        .capa-container {
            background: rgba(255, 255, 255, 0.1);
            padding: 40px;
            border-radius: 16px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            max-width: 400px;
            width: 90%;
        }

        h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
        }

        p {
            font-size: 1.1rem;
            margin-bottom: 30px;
            color: #c7d2fe;
        }

        .btn-iniciar {
            background-color: #f59e0b;
            color: #000000;
            font-size: 1.2rem;
            font-weight: bold;
            padding: 15px 32px;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            transition: transform 0.2s, background-color 0.2s;
            text-decoration: none;
            display: inline-block;
        }

        .btn-iniciar:hover {
            background-color: #fbbf24;
            transform: scale(1.05);
        }
    </style>
</head>
<body>

    <div class="capa-container">
        <h1>O Enigma do Castelo nas Nuvens</h1>
        <p>Uma jornada onde suas escolhas definem o seu destino.</p>
        <button class="btn-iniciar" onclick="iniciarJogo()">Iniciar Aventura</button>
    </div>

    <script>
        function iniciarJogo() {
            // Substitua 'historia.html' pelo nome da sua tela principal de história
            window.location.href = 'historia.html'; 
        }
    </script>

</body>
</html>
