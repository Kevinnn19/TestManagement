document.addEventListener("DOMContentLoaded", function () {
    let subjectSelect = document.getElementById("subject");
    let topicSelect = document.getElementById("topic");
    let startBtn = document.getElementById("start-test-btn");

    subjectSelect.addEventListener("change", function () {
        let subjectId = subjectSelect.value;

        if (subjectId) {
            fetch(`/get-topics/${subjectId}/`)  // Check if this URL works
                .then(response => response.json())
                .then(data => {
                    topicSelect.innerHTML = '<option value="">-- Select a Topic --</option>';

                    if (data.topics.length > 0) {
                        data.topics.forEach(topic => {
                            let option = document.createElement("option");
                            option.value = topic.id;
                            option.textContent = topic.name;
                            topicSelect.appendChild(option);
                        });
                        topicSelect.disabled = false;
                    } else {
                        topicSelect.innerHTML = '<option value="">No Topics Available</option>';
                        topicSelect.disabled = true;
                    }
                })
                .catch(error => console.error("Error fetching topics:", error));
        } else {
            topicSelect.innerHTML = '<option value="">-- Select a Topic --</option>';
            topicSelect.disabled = true;
            startBtn.disabled = true;
        }
    });

    topicSelect.addEventListener("change", function () {
        startBtn.disabled = !this.value;
    });
});
