import { LibraryCategory, LibraryExcerpt } from '../types/game';

export const LIBRARY: LibraryExcerpt[] = [
  // --- 1. POSITIVE & STOIC FOCUS ---
  {
    id: 'pos_arena',
    category: 'positive',
    title: 'The Man in the Arena',
    author: 'Theodore Roosevelt',
    description: 'The iconic tribute to grit, courage, and resilience.',
    rawText: 'It is not the critic who counts; not the man who points out how the strong man stumbles, or where the doer of deeds could have done them better. The credit belongs to the man who is actually in the arena, whose face is marred by dust and sweat and blood.',
  },
  {
    id: 'pos_aurelius',
    category: 'positive',
    title: 'Power Over Your Mind',
    author: 'Marcus Aurelius',
    description: 'Stoic mastery over external circumstance.',
    rawText: 'You have power over your mind not outside events. Realize this, and you will find strength. The happiness of your life depends upon the quality of your thoughts. Waste no more time arguing about what a good man should be. Be one.',
  },
  {
    id: 'pos_discipline',
    category: 'positive',
    title: 'Relentless Daily Progress',
    author: 'Studio Principles',
    description: 'Clarity, calm precision, and compounding momentum.',
    rawText: 'Small daily disciplines compounded over time generate monumental results. Do not let minor distractions break your concentration. Move with deliberate stillness, maintain calm breathing, and let your thumbs flow across the glass.',
  },

  // --- 2. JOKES & WIT ---
  {
    id: 'joke_dev_life',
    category: 'jokes',
    title: 'Software Developer Realities',
    author: 'Tech Humor',
    description: 'Why light attracts bugs and off-by-one errors.',
    rawText: 'Why do programmers prefer dark mode? Because light attracts bugs. There are only two hard problems in computer science: cache invalidation, naming things, and off-by-one errors. It works on my machine, so we are shipping it!',
  },
  {
    id: 'joke_one_liners',
    category: 'jokes',
    title: 'Sharp One-Liners',
    author: 'Classic Wit',
    description: 'Punchy quick-witted thoughts.',
    rawText: 'I told my doctor that I broke my arm in two places. He told me to stop going to those places. I asked my wife if I was the only one she ever loved. She said yes, all the others were nines and tens. Experience is something you do not get until just after you need it.',
  },
  {
    id: 'joke_coffee',
    category: 'jokes',
    title: 'The Thermodynamics of Coffee',
    author: 'Office Humor',
    description: 'Converting caffeine into production code.',
    rawText: 'A mathematician, a physicist, and an engineer walk into a cafe. The barista asks if everyone wants coffee. The mathematician says: I do not know. The physicist says: I do not know. The engineer says: Yes, we all want coffee now!',
  },

  // --- 3. FAMOUS POETRY ---
  {
    id: 'poem_frost',
    category: 'poetry',
    title: 'The Road Not Taken',
    author: 'Robert Frost',
    description: 'Two roads diverged in a yellow wood.',
    rawText: 'Two roads diverged in a yellow wood, and sorry I could not travel both and be one traveler, long I stood and looked down one as far as I could to where it bent in the undergrowth. I took the one less traveled by, and that has made all the difference.',
  },
  {
    id: 'poem_invictus',
    category: 'poetry',
    title: 'Invictus',
    author: 'William Ernest Henley',
    description: 'I am the master of my fate, the captain of my soul.',
    rawText: 'Out of the night that covers me, black as the pit from pole to pole, I thank whatever gods may be for my unconquerable soul. In the fell clutch of circumstance I have not winced nor cried aloud. Under the bludgeonings of chance my head is bloody, but unbowed.',
  },
  {
    id: 'poem_sonnet18',
    category: 'poetry',
    title: 'Sonnet 18',
    author: 'William Shakespeare',
    description: 'Shall I compare thee to a summer day?',
    rawText: 'Shall I compare thee to a summer day? Thou art more lovely and more temperate. Rough winds do shake the darling buds of May, and summer lease hath all too short a date. But thy eternal summer shall not fade.',
  },

  // --- 4. CLASSIC LITERATURE ---
  {
    id: 'lit_art_of_war',
    category: 'literature',
    title: 'The Art of War',
    author: 'Sun Tzu',
    description: 'Subduing the enemy without fighting.',
    rawText: 'The supreme art of war is to subdue the enemy without fighting. In the midst of chaos, there is also opportunity. Let your rapidity be that of the wind, your compactness that of the forest.',
  },
  {
    id: 'lit_moby_dick',
    category: 'literature',
    title: 'Moby Dick',
    author: 'Herman Melville',
    description: 'Call me Ishmael and sail the watery parts.',
    rawText: 'Call me Ishmael. Some years ago, having little or no money in my purse, and nothing particular to interest me on shore, I thought I would sail about a little and see the watery part of the world.',
  },
  {
    id: 'lit_dracula',
    category: 'literature',
    title: 'Dracula',
    author: 'Bram Stoker',
    description: 'Welcome to my house, enter freely.',
    rawText: 'Welcome to my house! Enter freely and of your own free will! He made no motion of stepping to meet me, but stood like a statue, as though his gesture of welcome had fixed him into stone.',
  },
];

export const getExcerptsByCategory = (cat: LibraryCategory): LibraryExcerpt[] => {
  return LIBRARY.filter((item) => item.category === cat);
};

export const getExcerptById = (id: string): LibraryExcerpt => {
  return LIBRARY.find((item) => item.id === id) || LIBRARY[0];
};

export const formatTextTokens = (
  rawText: string,
  includePunctuation: boolean,
  strictCaps: boolean
): string[] => {
  let cleaned = rawText.replace(/[—–]/g, ' ');

  if (!includePunctuation) {
    cleaned = cleaned.replace(/[^a-zA-Z0-9\s]/g, '');
  }

  if (!strictCaps) {
    cleaned = cleaned.toLowerCase();
  }

  return cleaned.split(/\s+/).filter((w) => w.length > 0);
};
