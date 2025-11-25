<script>

function toggletodostatus(todo_id){

    fetch(`/togglestatus/${todo_id}`)
    .then(res => res.json())
    .then(data => {

        const done = data.status;

        // ALL elements
        const itemAll = document.getElementById(`todo-${todo_id}-all`);
        const titleAll = document.getElementById(`todo-title-${todo_id}-all`);

        // ACTIVE
        const itemActive = document.getElementById(`todo-${todo_id}-active`);
        const titleActive = document.getElementById(`todo-title-${todo_id}-active`);

        // COMPLETED
        const itemCompleted = document.getElementById(`todo-${todo_id}-completed`);
        const titleCompleted = document.getElementById(`todo-title-${todo_id}-completed`);

        // Lists
        const activeList = document.getElementById("activetodos");
        const completedList = document.getElementById("completedtodos");


        /* 🔥 تحديث تبويب All */
        if (done){
            titleAll.style.textDecoration = "line-through";
            itemAll.querySelector("input").checked = true;
        } else {
            titleAll.style.textDecoration = "none";
            itemAll.querySelector("input").checked = false;
        }


        /* 🔥 نقل بين Active ↔ Completed */
        if (done){
            // من Active → Completed
            if (itemActive) itemActive.remove();

            if (!itemCompleted){
                let clone = itemAll.cloneNode(true);
                clone.id = `todo-${todo_id}-completed`;
                clone.querySelector("span").id = `todo-title-${todo_id}-completed`;
                completedList.appendChild(clone);
            }

        } else {
            // من Completed → Active
            if (itemCompleted) itemCompleted.remove();

            if (!itemActive){
                let clone = itemAll.cloneNode(true);
                clone.id = `todo-${todo_id}-active`;
                clone.querySelector("span").id = `todo-title-${todo_id}-active`;
                activeList.appendChild(clone);
            }
        }

    });

}

</script>