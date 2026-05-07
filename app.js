async function startSniff(){
    await fetch("/start");
}

async function stopSniff(){
    await fetch("/stop");
}

async function load(){
    const res = await fetch("/live");
    const data = await res.json();

    // packets table
    const table = document.getElementById("table");
    table.innerHTML = "";

    data.packets.forEach(p => {
        table.innerHTML += `
        <tr>
            <td>${p.src}</td>
            <td>${p.dst}</td>
            <td>${p.proto}</td>
            <td>${p.length}</td>
        </tr>`;
    });

    // stats
    document.getElementById("stats").innerHTML =
        `Total: ${data.stats.total} |
         Avg: ${data.stats.avg.toFixed(2)} |
         Fingerprint: ${data.stats.fingerprint}`;

    drawChart(data.stats.protocols);
}

function drawChart(protocols){
    const ctx = document.getElementById("chart");

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: Object.keys(protocols),
            datasets: [{
                data: Object.values(protocols)
            }]
        }
    });
}

setInterval(load, 1000);