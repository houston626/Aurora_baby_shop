window.onload = function() {
    const priceInput = document.getElementById('id_price');
    const discountPriceInput = document.getElementById('id_discount_price');
    const discountPercentInput = document.getElementById('id_discount_percent');

    function calculateByPrice() {
        const price = parseFloat(priceInput.value);
        const discPrice = parseFloat(discountPriceInput.value);
        if (price > 0 && discPrice > 0) {
            const percent = Math.round(100 - (discPrice * 100 / price));
            discountPercentInput.value = percent;
        }
    }

    function calculateByPercent() {
        const price = parseFloat(priceInput.value);
        const percent = parseFloat(discountPercentInput.value);
        if (price > 0 && percent >= 0) {
            const discPrice = (price - (price * percent / 100)).toFixed(2);
            discountPriceInput.value = discPrice;
        }
    }

    // Слушаем изменения
    discountPriceInput.addEventListener('input', calculateByPrice);
    discountPercentInput.addEventListener('input', calculateByPercent);
    priceInput.addEventListener('input', () => {
        if (discountPercentInput.value) calculateByPercent();
    });
};