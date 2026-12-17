// Runs the Actor, waits for it (up to 5 minutes) and returns the rows of its dataset. Node 18+, no packages to install.
const ACTOR = 'artem_romanov~telegram-channels';

export async function runActor(input, maxUsd = 0.2) {
    const token = process.env.APIFY_TOKEN;
    if (!token) throw new Error('Set APIFY_TOKEN first: Apify Console -> Settings -> API & Integrations.');
    const url = `https://api.apify.com/v2/acts/${ACTOR}/run-sync-get-dataset-items?maxTotalChargeUsd=${maxUsd}`;
    const response = await fetch(url, {
        method: 'POST',
        headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
        body: JSON.stringify(input),
    });
    if (!response.ok) throw new Error(`Apify answered ${response.status}: ${(await response.text()).slice(0, 500)}`);
    return response.json();
}
