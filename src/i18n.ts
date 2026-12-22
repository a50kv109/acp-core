import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

const resources = {
  en: {
    translation: {
      "title": "Deterministic Engineering Reflex Runtime",
      "description": "High-integrity local safety diagnostics toolkit for autonomous systems, robotics, and industrial automation.",
      "safety_grade": "Safety Grade",
      "zero_learning": "Zero-Learning",
      "deterministic": "Deterministic",
      "architecture": "Architecture",
      "integration": "Integration Example",
      "initialize_sdk": "Initialize SDK",
      "supervisor_logic": "External Supervisor Logic",
      "view_quick_start": "View Quick Start Guide",
      "about": "About",
      "about_text": "Deterministic Engineering Reflex Runtime for mission-critical diagnostics. Not an application. An engineering SDK for localized safety logic.",
      "engineering_sdk": "Engineering SDK",
      "mit_license": "MIT License",
      "releases": "Releases",
      "last_week": "Today",
      "release_note": "+ Frozen Core Reflex Engine release",
      "languages": "Languages",
      "python": "Python",
      "documentation": "Documentation",
      "security_policy": "Security Policy",
      "safety_standards": "Safety Standards",
      "public": "Public"
    }
  },
  ru: {
    translation: {
      "title": "Детерминированная инженерная рефлексивная среда выполнения",
      "description": "Инструментарий локальной диагностики безопасности с высокой целостностью для автономных систем, робототехники и промышленной автоматизации.",
      "safety_grade": "Уровень безопасности",
      "zero_learning": "Без обучения",
      "deterministic": "Детерминированный",
      "architecture": "Архитектура",
      "integration": "Пример интеграции",
      "initialize_sdk": "Инициализация SDK",
      "supervisor_logic": "Логика внешнего супервизора",
      "view_quick_start": "Руководство по быстрому старту",
      "about": "О проекте",
      "about_text": "Детерминированная инженерная рефлексивная среда выполнения для критически важной диагностики. Не приложение. Инженерный SDK для локализованной логики безопасности.",
      "engineering_sdk": "Инженерный SDK",
      "mit_license": "Лицензия MIT",
      "releases": "Релизы",
      "last_week": "Сегодня",
      "release_note": "+ Релиз Frozen Core Reflex Engine",
      "languages": "Языки",
      "python": "Python",
      "documentation": "Документация",
      "security_policy": "Политика безопасности",
      "safety_standards": "Стандарты безопасности",
      "public": "Публичный"
    }
  }
};

i18n
  .use(initReactI18next)
  .init({
    resources,
    lng: 'en',
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false
    }
  });

export default i18n;
