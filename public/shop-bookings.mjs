const statusLabels = {
    comingSoon: 'Coming soon',
    openingSoon: 'Bookings opening soon',
    open: 'Bookings open',
    limited: 'Limited availability',
    soldOut: 'Sold out',
    closed: 'Bookings closed',
    cancelled: 'Cancelled',
    completed: 'Completed'
};

export function bookingPresentation(event, now = Date.now()) {
    let status = Object.hasOwn(statusLabels, event.status) ? event.status : 'closed';
    const end = Date.parse(event.endsAt);
    const opens = event.bookingOpensAt ? Date.parse(event.bookingOpensAt) : -Infinity;
    const closes = event.bookingClosesAt ? Date.parse(event.bookingClosesAt) : end;
    let destination;
    try {
        const url = new URL(event.bookingUrl);
        if (url.origin === 'https://lewismcdiarmid.wixsite.com' &&
            url.pathname.startsWith('/my-site-2/') &&
            !['/my-site-2/book-online', '/my-site-2/category/all-products'].includes(url.pathname.replace(/\/$/, ''))) {
            destination = url.href;
        }
    } catch {
        // A missing or malformed destination leaves bookings closed.
    }

    if (status !== 'cancelled' && end <= now) status = 'completed';
    if (status === 'open' || status === 'limited') {
        if (!(now < end && now < closes) || Number.isNaN(opens)) status = 'closed';
        else if (now < opens || (event.bookingVerified !== true && event.bookingVerified !== 'true') || !destination) status = 'openingSoon';
    }

    return {
        label: statusLabels[status],
        url: status === 'open' || status === 'limited' ? destination : undefined,
        price: event.price || 'View current ticket prices, availability and payment options when booking.',
        paymentDetails: event.paymentDetails
    };
}

function refreshBookingLinks() {
    for (const element of document.querySelectorAll('[data-wix-booking]')) {
        const presentation = bookingPresentation(element.dataset);
        element.querySelector('[data-booking-status]').textContent = presentation.label;
        const link = element.querySelector('[data-booking-link]');
        link.hidden = !presentation.url;
        if (presentation.url) link.href = presentation.url;
        else link.removeAttribute('href');
    }
}

if (typeof document !== 'undefined') {
    refreshBookingLinks();
    window.addEventListener('pageshow', refreshBookingLinks);
    window.setInterval(refreshBookingLinks, 1000);
}
