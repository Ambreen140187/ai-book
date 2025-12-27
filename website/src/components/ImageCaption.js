import React from 'react';
import clsx from 'clsx';
import styles from './ImageCaption.module.css';

// Try to import IdealImage, fallback to regular img if not available
const IdealImage = (props) => {
  if (typeof window !== 'undefined') {
    try {
      const { IdealImage: DocusaurusIdealImage } = require('@docusaurus/plugin-ideal-image/client');
      return <DocusaurusIdealImage {...props} />;
    } catch (e) {
      // Fallback to regular img if IdealImage is not available
      return <img {...props} />;
    }
  }
  return <img {...props} />;
};

const ImageCaption = ({ src, alt, caption, className = '', ...props }) => {
  return (
    <figure className={clsx(styles.imageCaption, className)}>
      <IdealImage
        img={src}
        alt={alt}
        className={styles.image}
        {...props}
      />
      {caption && (
        <figcaption className={styles.caption}>
          {caption}
        </figcaption>
      )}
    </figure>
  );
};

export default ImageCaption;