const startButton = document.getElementById("startButton");
const content = document.querySelector(".content");

function animateScreen(newHTML, onShown) {
    content.classList.remove("transition-in");
    content.classList.add("transition-out");

    setTimeout(() => {
        content.innerHTML = newHTML;
        content.classList.remove("transition-out");
        content.classList.add("transition-in");

        if (onShown) onShown();
    }, 700);
}

// ПЕРВАЯ СТРАНИЦА → КОТЯТА
startButton.addEventListener("click", () => {
    startButton.disabled = true;

    document.querySelectorAll(".cat").forEach(cat => {
        cat.classList.add("cat-hidden");
    });

    animateScreen(`
        <p class="subtitle">SYSTEM NOTIFICATION</p>
        <h1>ALINA<span>!</span></h1>
        <div class="line"></div>

        <p class="message">
            Система обнаружила двух подозрительных личностей.
            <br>
            Кажется, они пришли поздравить тебя!
        </p>

        <div class="kitten-grid">
            <div class="kitten-card">
                <img class="kitten-photo"
                src="https://tailandfur.com/wp-content/uploads/2014/10/Cute-Cat-Pictures-29.jpg"
                alt="Рыжий котёнок">
                <p class="kitten-caption">
                    «Алина, я вообще-то подарок!»
                </p>
            </div>

            <div class="kitten-card">
                <img class="kitten-photo"
                src="https://cdn.ennxo.com/uploads/products/640/cba8e35487b546a5ac8f49501f1a9601.jpg"
                alt="Котёнок">
                <p class="kitten-caption">
                    «Мне сказали, тут именинница. Где вкусняшки?»
                </p>
            </div>
        </div>

        <button id="nextButton">NEXT MESSAGE →</button>
    `, () => {
        document.getElementById("nextButton").addEventListener("click", showGreeting);
    });
});

// ВТОРАЯ СТРАНИЦА → ПОЗДРАВЛЕНИЕ
function showGreeting() {
    animateScreen(`
        <p class="subtitle">PERSONAL TRANSMISSION</p>

        <h1>FOR <span>ALINA</span></h1>

        <div class="line"></div>

        <p class="message">
            Алина, с днём рождения!<br><br>

            Знаешь, я решил немного заморочиться
            и сделать для тебя кое-что необычное.
            Надеюсь, эта маленькая программа
            хотя бы немного поднимет тебе настроение.<br><br>

            Желаю тебе побольше дней, когда всё
            складывается именно так, как хочется.
            Побольше искреннего смеха, приятных
            неожиданностей и людей, рядом с которыми
            можно не притворяться кем-то другим.<br><br>

            Не теряй свою индивидуальность,
            не переставай удивлять окружающих
            и, пожалуйста, почаще улыбайся.<br><br>

            А ещё пусть в твоей жизни будет как можно
            больше маленьких чудес.
            Некоторые из них, как оказалось,
            вполне можно запрограммировать. ;)
        </p>

        <p class="footer">WITH CARE ♥ HAPPY BIRTHDAY</p>

        <button id="finalButton">CHECK SYSTEM STATUS →</button>
    `, () => {
        document.getElementById("finalButton").addEventListener("click", showLoading);
    });
}

// ТРЕТЬЯ СТРАНИЦА → ЗАГРУЗКА
function showLoading() {
    animateScreen(`
        <p class="subtitle">FINAL SYSTEM DIAGNOSTICS</p>

        <h1>ANALYZING<span>...</span></h1>

        <div class="line"></div>

        <p class="message" id="loadingStatus">
            Анализируем уровень очарования...
        </p>

        <div class="loading-track">
            <div class="loading-fill" id="loadingFill"></div>
        </div>

        <p class="loading-percent" id="loadingPercent">0%</p>

        <p class="footer">PLEASE WAIT...</p>
    `, startProgress);
}

function startProgress() {
    const fill = document.getElementById("loadingFill");
    const percent = document.getElementById("loadingPercent");
    const status = document.getElementById("loadingStatus");

    let progress = 0;

    const timer = setInterval(() => {
        progress += 1;

        fill.style.width = progress + "%";
        percent.textContent = progress + "%";

        if (progress === 30) {
            status.textContent = "Обнаружена необычная улыбка...";
        }

        if (progress === 65) {
            status.textContent = "Критический уровень милоты...";
        }

        if (progress === 90) {
            status.textContent = "Система начинает перегреваться...";
        }

        if (progress >= 100) {
            clearInterval(timer);

            status.textContent = "АНАЛИЗ ЗАВЕРШЁН";

            setTimeout(showError, 900);
        }
    }, 45);
}

// ФИНАЛ → СИСТЕМА СЛОМАЛАСЬ
function showError() {
    animateScreen(`
        <div class="system-crash">
            <p class="subtitle">SYSTEM FAILURE // 001</p>

            <h1>ОШИБКА<span>!</span></h1>

            <div class="line"></div>

            <h2 class="error-title">ВСЁ СЛОМАЛОСЬ.</h2>

            <p class="message">
                Уровень очарования именинницы
                превышает допустимые значения.<br><br>

                Перезапуск системы невозможен.<br><br>

                Администратор тоже не знает, что делать.
            </p>

            <p class="footer">
                SYSTEM STATUS: TOO CUTE TO HANDLE
            </p>
        </div>
    `);

    setTimeout(() => {
        document.querySelector(".screen").classList.add("wall-cracking");
    }, 1000);
}