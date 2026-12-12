for (const preview of document.querySelectorAll('[data-archive-preview]')) {
    const slidesRegion = preview.querySelector('.archive-preview-slides');
    const slides = [...slidesRegion.children];
    const controls = preview.querySelector('.archive-preview-controls');
    const playButton = controls.querySelector('[data-archive-play]');
    const position = controls.querySelector('[data-archive-position]');
    const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
    let index = 0;
    let timer;
    let playing = !reducedMotion.matches;
    let hovered = false;
    let visible = false;

    function showSlide(next) {
        slides[index].hidden = true;
        index = (next + slides.length) % slides.length;
        slides[index].hidden = false;
        if (position) position.textContent = `${index + 1} / ${slides.length}`;
    }

    function updatePlayback() {
        clearInterval(timer);
        playButton.textContent = playing ? 'Pause slideshow' : 'Play slideshow';
        const rotating = playing && visible && !hovered && !document.hidden;
        slidesRegion.setAttribute('aria-live', rotating ? 'off' : 'polite');
        if (rotating) timer = setInterval(() => showSlide(index + 1), 5500);
    }

    function selectSlide(offset) {
        playing = false;
        updatePlayback();
        showSlide(index + offset);
    }

    controls.querySelector('[data-archive-prev]').addEventListener('click', () => selectSlide(-1));
    controls.querySelector('[data-archive-next]').addEventListener('click', () => selectSlide(1));
    playButton.addEventListener('click', () => {
        playing = !playing;
        updatePlayback();
    });
    preview.addEventListener('focusin', event => {
        if (event.target !== playButton) {
            playing = false;
            updatePlayback();
        }
    });
    preview.addEventListener('pointerenter', event => {
        if (event.pointerType === 'mouse') {
            hovered = true;
            updatePlayback();
        }
    });
    preview.addEventListener('pointerleave', () => {
        hovered = false;
        updatePlayback();
    });
    reducedMotion.addEventListener('change', event => {
        if (event.matches) {
            playing = false;
            updatePlayback();
        }
    });
    document.addEventListener('visibilitychange', updatePlayback);
    new IntersectionObserver(([entry]) => {
        visible = entry.isIntersecting;
        updatePlayback();
    }, { threshold: .25 }).observe(preview);

    showSlide(0);
    controls.hidden = false;
    updatePlayback();
}
