let l = 'en'; try { l = localStorage.getItem('edi-lang') === 'fa' ? 'fa' : 'en' } catch {}
document.documentElement.lang = l; document.documentElement.dir = l === 'fa' ? 'rtl' : 'ltr';
document.querySelectorAll('[data-en]').forEach(e => e.textContent = e.dataset[l]);
