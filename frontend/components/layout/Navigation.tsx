'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import styles from './Navigation.module.css';

export default function Navigation() {
  const pathname = usePathname();

  return (
    <nav className={styles.navbar}>
      <div className={styles.navContainer}>
        <Link href="/" className={styles.logo}>
          <div className={styles.logoIcon}>🤖</div>
          <span>TechFlow<span style={{ color: '#ec4899' }}>Support</span></span>
        </Link>

        <ul className={styles.navLinks}>
          <li>
            <Link
              href="/"
              className={`${styles.navLink} ${pathname === '/' ? styles.active : ''}`}
            >
              Home
            </Link>
          </li>
          <li>
            <Link
              href="/support"
              className={`${styles.navLink} ${pathname === '/support' ? styles.active : ''}`}
            >
              Get Help
            </Link>
          </li>
          <li>
            <Link
              href="/track"
              className={`${styles.navLink} ${pathname === '/track' ? styles.active : ''}`}
            >
              Check Status
            </Link>
          </li>
          <li>
            <Link
              href="/dashboard"
              className={`${styles.navLink} ${pathname === '/dashboard' ? styles.active : ''}`}
            >
              Dashboard
            </Link>
          </li>
        </ul>
      </div>
    </nav>
  );
}
