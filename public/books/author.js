'use strict';

document.querySelectorAll('[data-book-display]').forEach((display) => {
    const faces = {
        front: display.querySelector('.author-front'),
        back: display.querySelector('.author-back')
    };
    const controls = Array.from(display.querySelectorAll('[data-book-face]'));
    const enlarge = display.querySelector('[data-book-enlarge]');
    const dialog = display.querySelector('dialog');
    const fullCover = dialog.querySelector('img');
    let trigger;

    function showSide(side) {
        display.dataset.side = side;
        controls.forEach((button) => {
            button.setAttribute('aria-pressed', String(button.dataset.bookFace === side));
        });
        Object.entries(faces).forEach(([name, face]) => {
            const active = name === side;
            face.setAttribute('aria-hidden', String(!active));
            face.tabIndex = active ? 0 : -1;
        });
        enlarge.href = faces[side].href;
        enlarge.textContent = 'Enlarge ' + side + ' cover';
    }

    controls.forEach((button) => {
        button.hidden = false;
        button.addEventListener('click', () => showSide(button.dataset.bookFace));
    });
    display.querySelector('[data-book-back-fallback]').hidden = true;
    showSide('front');

    [enlarge, ...Object.values(faces)].forEach((link) => {
        link.addEventListener('click', (event) => {
            if (typeof dialog.showModal !== 'function' || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
            event.preventDefault();
            trigger = link;
            fullCover.alt = faces[display.dataset.side].querySelector('img').alt;
            fullCover.src = link.href;
            dialog.showModal();
        });
    });
    dialog.addEventListener('close', () => trigger?.focus());
});
