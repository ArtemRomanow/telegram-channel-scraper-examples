// Comments under the newest posts of a channel, one row each, saved as JSON.
//   node comments.mjs tginfo 3 50      (channel, posts, comments per post)
import { writeFileSync } from 'node:fs';
import { runActor } from './run-actor.mjs';

const [channel = 'tginfo', posts = '3', perPost = '50'] = process.argv.slice(2);
const rows = await runActor({
    channels: [channel],
    maxPostsPerChannel: Number(posts),
    includeComments: true,
    maxCommentsPerPost: Number(perPost),
    commentsAsRows: true,
});
const comments = rows.filter((row) => row.type === 'comment');
writeFileSync('comments.json', JSON.stringify(comments, null, 2));
console.log(`${rows.length - comments.length} post(s), ${comments.length} comment(s) -> comments.json`);
