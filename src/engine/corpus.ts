import { SampledPassage, CorpusBook } from '../types/game';

interface CorpusSource {
  id: CorpusBook;
  title: string;
  author: string;
  lines: string[];
}

export const CORPUS: Record<CorpusBook, CorpusSource> = {
  sherlock: {
    id: 'sherlock',
    title: 'The Adventures of Sherlock Holmes',
    author: 'Arthur Conan Doyle',
    lines: [
      'To Sherlock Holmes she is always the woman.',
      'I have seldom heard him mention her under any other name.',
      'In his eyes she eclipses and predominates the whole of her sex.',
      'It was not that he felt any emotion akin to love for Irene Adler.',
      'All emotions, and that one particularly, were abhorrent to his cold precision.',
      'He was, I take it, the most perfect reasoning machine that the world has seen.',
      'Grit in a sensitive instrument, or a crack in a high-power lens, would not be more disturbing.',
      'Yet there was but one woman to him, and that woman was the late Irene Adler, of dubious memory.',
      'We had heard nothing of our client, but the morning papers were full of the tragedy.',
      'It was a cool autumn morning, and the wind blew briskly down Baker Street.',
      'You see, my dear Watson, but you do not observe.',
      'The distinction between seeing and observing is perfectly clear to my mind.',
      'A slow and heavy step was heard upon the stairs and in the passage.',
      'A man entered who could hardly have been less than six feet six inches in height.',
      'His dress was rich with a richness which would, in England, be looked upon as akin to bad taste.',
      'Heavy bands of astrakhan were slashed across the sleeves and fronts of his double-breasted coat.',
      'He held a broad-brimmed hat in his hand, while he wore across the upper part of his face a black vizard mask.',
      'Please take a seat, said Holmes. This is my friend and colleague, Dr. Watson.',
    ],
  },
  alice: {
    id: 'alice',
    title: "Alice's Adventures in Wonderland",
    author: 'Lewis Carroll',
    lines: [
      'Alice was beginning to get very tired of sitting by her sister on the bank.',
      'Once or twice she had peeped into the book her sister was reading.',
      'What is the use of a book, thought Alice, without pictures or conversations?',
      'So she was considering whether the pleasure of making a daisy-chain was worth the trouble.',
      'Suddenly a White Rabbit with pink eyes ran close by her.',
      'There was nothing so very remarkable in that; nor did Alice think it so very much out of the way.',
      'Oh dear! Oh dear! I shall be late! exclaimed the Rabbit, taking a watch from its waistcoat.',
      'Burning with curiosity, she ran across the field after it, and fortunately was just in time to see it pop down a hole.',
      'In another moment down went Alice after it, never once considering how she was to get out again.',
      'The rabbit-hole went straight on like a tunnel for some way, and then dipped suddenly down.',
      'Down, down, down. Would the fall never come to an end?',
      'I must be getting somewhere near the center of the earth, she said aloud.',
      'Presently she began again: I wonder if I shall fall right through the earth!',
      'How funny it will seem to come out among the people that walk with their heads downward!',
      'Down, down, down. There was nothing else to do, so Alice soon began talking again.',
      'Dinah will miss me very much tonight, I should think!',
    ],
  },
  aurelius: {
    id: 'aurelius',
    title: 'Meditations',
    author: 'Marcus Aurelius',
    lines: [
      'When you arise in the morning think of what a precious privilege it is to be alive.',
      'You have power over your mind, not outside events. Realize this, and you will find great strength.',
      'The happiness of your life depends upon the quality of your thoughts.',
      'Waste no more time arguing about what a good man should be. Be one.',
      'The soul becomes dyed with the color of its thoughts.',
      'Accept the things to which fate binds you, and love the people with whom fate brings you together.',
      'Never let the future disturb you; you will meet it with the same weapons of reason.',
      'Dwell on the beauty of life. Watch the stars, and see yourself running with them.',
      'Very little is needed to make a happy life; it is all within yourself in your way of thinking.',
      'The best revenge is to be unlike him who performed the injury.',
      'Look well into yourself; there is a source of strength which will always spring up if you will always look.',
      'Pass through this brief patch of time in harmony with nature, and come to your journey end with content.',
      'Everything we hear is an opinion, not a fact. Everything we see is a perspective, not the truth.',
      'If it is not right do not do it; if it is not true do not say it.',
      'Confine yourself to the present.',
      'The memory of everything is very soon overwhelmed in time.',
    ],
  },
  frankenstein: {
    id: 'frankenstein',
    title: 'Frankenstein',
    author: 'Mary Shelley',
    lines: [
      'You will rejoice to hear that no disaster has accompanied the commencement of an enterprise.',
      'I am already far north of London, and as I walk in the streets, I feel a cold northern breeze.',
      'This breeze, which has traveled from the regions towards which I am advancing, gives me a foretaste of those icy climes.',
      'Six years have passed since I resolved on my present undertaking.',
      'I can even now remember the hour from which I dedicated myself to this great enterprise.',
      'I commenced by inuring my body to hardship; I accompanied the whale-fishers on several expeditions.',
      'I voluntarily endured cold, famine, thirst, and want of sleep.',
      'My thoughts were once filled with sublime and transcendent visions of intellectual discovery.',
      'Life and death appeared to me ideal bounds, which I should first break through, and pour a torrent of light.',
      'No one can conceive the variety of feelings which bore me onwards, like a whirlwind.',
      'A new species would bless me as its creator and source; many happy natures would owe their being to me.',
      'Learn from me, if not by my precepts, at least by my example, how dangerous is the acquirement of knowledge.',
      'No one can imagine the variety of feelings which bore me onwards, like a whirlwind, among the first days of discovery.',
      'I collected bones from charnel-houses and disturbed, with profane fingers, the tremendous secrets of the human frame.',
      'It was on a dreary night of November that I beheld the accomplishment of my toils.',
    ],
  },
  pride_prejudice: {
    id: 'pride_prejudice',
    title: 'Pride and Prejudice',
    author: 'Jane Austen',
    lines: [
      'It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife.',
      'However little known the feelings of such a man may be, this truth is well fixed in the minds of the surrounding families.',
      'My dear Mr. Bennet, said his lady to him one day, have you heard that Netherfield Park is let at last?',
      'Mr. Bennet replied that he had not.',
      'But it is, returned she; for Mrs. Long has just been here, and she told me all about it.',
      'Mr. Bennet made no answer, waiting for the disclosure with patient amusement.',
      'Do you not want to know who has taken it? cried his wife impatiently.',
      'You want to tell me, and I have no objection to hearing it.',
      'Why, my dear, you must know, Mrs. Long says that Netherfield is taken by a young man of large fortune from the north.',
      'What a fine thing for our girls! What an established opportunity!',
      'How so? How can it affect them? You must visit him as soon as he arrives.',
      'I see no occasion for that. You and the girls may go, or you may send them by themselves.',
      'Mr. Bennet was so odd a mixture of quick parts, sarcastic humor, reserve, and caprice, that the experience of three-and-twenty years had been insufficient to make his wife understand his character.',
    ],
  },
  dracula: {
    id: 'dracula',
    title: 'Dracula',
    author: 'Bram Stoker',
    lines: [
      'The train arrived at Klausenburgh on the evening of the third of May.',
      'I made my way through the streets and found the hotel which had been described to me.',
      'The inhabitants of the district are very picturesque and wear strange, colorful cloaks.',
      'Welcome to my house! Enter freely and of your own free will!',
      'He made no motion of stepping to meet me, but stood like a statue, as though his gesture of welcome had fixed him into stone.',
      'The moment I had come within the door, he stepped forward and taking my hand held it with a grip of steel.',
      'His hand was as cold as ice, more like the hand of a dead than a living man.',
      'I am Dracula; and I bid you welcome, Mr. Harker, to my home.',
      'Come in; the night air is chill, and you must need to eat and rest.',
      'The light fell on a hard-looking mouth, with very red lips and sharp-looking teeth.',
      'As he spoke, he put his hands on my shoulders, and I shuddered at his touch.',
    ],
  },
  verne: {
    id: 'verne',
    title: 'Twenty Thousand Leagues Under the Sea',
    author: 'Jules Verne',
    lines: [
      'The year 1866 was signalized by a remarkable incident, a mysterious and puzzling phenomenon.',
      'For some time past vessels had been met by an enormous object, a long thing, spindle-shaped, occasionally phosphorescent.',
      'The monster was several hundred feet long and possessed incredible speed and agility.',
      'The sea was illuminated by an electric radiance that cast a strange glow across the waves.',
      'Captain Nemo looked at me with cold, penetrating eyes that seemed to read my very soul.',
      'You love the sea, Professor? Yes; I love it! The sea is everything.',
      'It covers seven tenths of the terrestrial globe. Its breath is pure and healthy.',
      'It is an immense reserve of nature, where life stirs and unfolds in majestic mystery.',
      'Here reigns supreme tranquility. The sea does not belong to despots.',
      'Upon its surface they can still exercise iniquitous rights, fight, tear each other to pieces.',
      'Ah, sir, live in the bosom of the waters! There alone is independence!',
    ],
  },
};

export const sampleContiguousPassage = (
  preferredBook?: CorpusBook,
  lineCount: number = 6
): SampledPassage => {
  const books: CorpusBook[] = ['sherlock', 'alice', 'aurelius', 'frankenstein', 'pride_prejudice', 'dracula', 'verne'];
  const bookKey = preferredBook || books[Math.floor(Math.random() * books.length)];
  const source = CORPUS[bookKey] || CORPUS.sherlock;

  const total = source.lines.length;
  const count = Math.min(lineCount, total);
  const maxStart = total - count;
  const startIndex = Math.floor(Math.random() * (maxStart + 1));

  const sampledLines = source.lines.slice(startIndex, startIndex + count);
  const rawText = sampledLines.join(' ');

  return {
    id: `${source.id}_${startIndex}`,
    sourceTitle: source.title,
    author: source.author,
    rawText,
    lineCount: count,
  };
};

export const formatPassageTokens = (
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
