const viewer = document.querySelector('#photo-viewer');
const photo = viewer.querySelector('#viewer-photo');
const title = viewer.querySelector('#viewer-title');
const count = viewer.querySelector('#viewer-count');
const controls = viewer.querySelector('.viewer-controls');
let catalog;
let collection;
let current = 0;
let opener;

function selectPhoto(offset) {
    const length = collection.photos.length;
    current = (current + offset + length) % length;
    const item = collection.photos[current];
    photo.alt = item.alt;
    photo.src = item.src;
    count.value = `Photo ${current + 1} of ${length}`;
}

if (typeof viewer.showModal === 'function') {
    for (const link of document.querySelectorAll('[data-gallery]')) {
        link.addEventListener('click', async event => {
            if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
            event.preventDefault();
            try {
                catalog ??= fetch('/media-archive/galleries.json').then(response => {
                    if (!response.ok) throw new Error('Gallery unavailable');
                    return response.json();
                });
                collection = (await catalog)[link.dataset.gallery];
                if (viewer.open) return;
                opener = link;
                current = 0;
                title.textContent = collection.title;
                controls.hidden = collection.photos.length === 1;
                selectPhoto(0);
                viewer.showModal();
            } catch {
                location.assign(link.href);
            }
        });
    }
    for (const button of controls.querySelectorAll('[data-step]')) {
        button.addEventListener('click', () => selectPhoto(Number(button.dataset.step)));
    }
    viewer.addEventListener('keydown', event => {
        if (collection.photos.length < 2 || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
        event.preventDefault();
        selectPhoto(event.key === 'ArrowLeft' ? -1 : 1);
    });
    viewer.addEventListener('close', () => opener?.focus());
}
