import React from 'react';
import Link from '@docusaurus/Link';
import clsx from 'clsx';
import styles from './ChapterNavigation.module.css';

function ChapterNavigation({ currentChapter, totalChapters = 5 }) {
  const chapterLinks = [];

  for (let i = 1; i <= totalChapters; i++) {
    const chapterId = i === 1 ? 'intro' : `ch${i}`;
    const chapterTitle = getChapterTitle(i);

    chapterLinks.push(
      <Link
        key={i}
        to={`/docs/${chapterId}`}
        className={clsx(
          styles.chapterLink,
          currentChapter === i && styles.activeChapter
        )}
        aria-current={currentChapter === i ? 'page' : undefined}
      >
        {chapterTitle}
      </Link>
    );
  }

  return (
    <nav className={styles.chapterNavigation} aria-label="Chapter navigation">
      <div className={styles.chapterLinks}>
        {chapterLinks}
      </div>
    </nav>
  );
}

function getChapterTitle(chapterNumber) {
  const titles = [
    "Introduction",
    "Foundations of AI-Native Development",
    "AI Infrastructure and Deployment Patterns",
    "Retrieval-Augmented Generation (RAG) Systems",
    "Intelligent Agent Systems",
    "Security and Authentication in AI Systems"
  ];

  return titles[chapterNumber] || `Chapter ${chapterNumber}`;
}

export default ChapterNavigation;