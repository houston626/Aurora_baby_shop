document.addEventListener('DOMContentLoaded', function () {

    document.querySelectorAll('[data-load-more]').forEach(function(button) {

        const container = button.closest('[data-pagination-wrapper]')
                                .querySelector('[data-paginated-container]');

        if (!container) return;

        let page = 2;

        button.addEventListener('click', function () {

            fetch(`?page=${page}`, {
                headers: {
                    "x-requested-with": "XMLHttpRequest"
                }
            })
            .then(response => response.json())
            .then(data => {

                container.insertAdjacentHTML('beforeend', data.html);

                if (data.has_next) {
                    page++;
                } else {
                    button.style.display = "none";
                }

            })
            .catch(error => console.error("Ошибка:", error));
        });

    });

});