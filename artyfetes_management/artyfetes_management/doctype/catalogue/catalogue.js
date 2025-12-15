// Copyright (c) 2025, Pierre and contributors
// For license information, please see license.txt

// Si le niveau est Catalogue, affiche la liste des univers
frappe.ui.form.on("Catalogue", {
    refresh(frm) {
        if (frm.doc.level === 'Catalogue') {
            frm.call({
                method: 'get_univers_list',
                doc: frm.doc,
                callback: function (r) {
                    if (r.message) {
                        let html = '<ul>';
                        r.message.forEach(u => {
                            html += `<li>${u.title || u.name}</li>`;
                        });
                        html += '</ul>';
                        frm.set_df_property('liste_univers', 'options', html);
                    }
                }
            });
        }
    },
});
