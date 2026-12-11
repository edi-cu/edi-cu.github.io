let l = 'en'; try { if (localStorage.getItem('edi-lang') === 'fa') l = 'fa' } catch {}
location.replace(l + '/' + location.hash);
