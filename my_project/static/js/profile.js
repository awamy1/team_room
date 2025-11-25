function displaySelectedImage(event, elementId) {
    const selectedImage = document.getElementById(elementId);
    const fileInput = event.target;

    if (fileInput.files && fileInput.files[0]) {
        const reader = new FileReader();

        reader.onload = function(e) {
            selectedImage.src = e.target.result;
        };

        reader.readAsDataURL(fileInput.files[0]);
    }
}




// function handleCheckboxChange(checkbox) {
//     if (checkbox.checked) {
//       fetch('/complete-task/', {
//         method: 'POST',
//         headers: {
//           'Content-Type': 'application/json',
//           'X-CSRFToken': '{{ csrf_token }}'
//         },
//         body: JSON.stringify({ status: 'done' })
//       })
//       .then(response => response.json())
//       .then(data => {
//         console.log('Task updated:', data);
//       })
//       .catch(error => {
//         console.error('Error:', error);
//       });
//     }
//   }
