// Compares channels: subscribers, posts per day, average views, engagement. One profile row per channel.
//   node compare-channels.mjs durov telegram tginfo
import { runActor } from './run-actor.mjs';

const channels = process.argv.slice(2);
if (!channels.length) channels.push('durov', 'telegram', 'tginfo');
const profiles = await runActor({ channels, profilesOnly: true });
console.table(
    profiles.map(({ title, subscribers, postsPerDay, avgViews, engagementRate }) => ({
        title,
        subscribers,
        postsPerDay,
        avgViews,
        engagementRate,
    })),
);
