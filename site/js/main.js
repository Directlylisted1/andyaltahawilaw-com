// Contact form: builds a mailto link to info@directlylisted.com in the
// visitor's own email app. Nothing is posted or stored on this site.
(function () {
	var form = document.getElementById('contact-form');
	if (!form) return;
	form.addEventListener('submit', function (e) {
		e.preventDefault();
		var v = function (name) { var el = form.elements[name]; return el && el.value ? el.value.trim() : ''; };
		var name = (v('first') + ' ' + v('last')).trim();
		var subject = 'Website inquiry from ' + (name || 'the contact form');
		var body = 'Name: ' + name + '\nEmail: ' + v('email') + '\nPhone / WhatsApp: ' + v('phone') + '\n\n' + v('message');
		window.location.href = 'mailto:info@directlylisted.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
		var note = form.querySelector('.form-note');
		if (note) note.textContent = 'Your email app should now be open with the message ready to send to info@directlylisted.com. If it did not open, email us directly.';
	});
})();
