# Technical SEO, MetadataRoute, JSON-LD & GA4 Patterns

## 1. Next.js App Router `app/robots.ts` & `app/sitemap.ts`
```typescript
import type { MetadataRoute } from "next";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
      disallow: ["/api/", "/admin/", "/checkout/", "/*?*sort="],
    },
    sitemap: "https://www.example.com/sitemap.xml",
  };
}
```

```typescript
import type { MetadataRoute } from "next";

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = "https://www.example.com";
  return [
    { url: baseUrl, lastModified: new Date(), changeFrequency: "daily", priority: 1 },
  ];
}
```

---

## 2. Modern Next.js 15+ Metadata & Hreflang
```typescript
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "AI Finance Terminal | Gerçek Zamanlı Piyasa Analizi",
  description: "Finansal piyasaları derinlemesine analiz edin, veriye dayalı kararlar alın.",
  alternates: {
    canonical: "https://www.example.com/products/ai-terminal",
    languages: {
      en: "https://www.example.com/en/products/ai-terminal",
      tr: "https://www.example.com/tr/products/ai-terminal",
      "x-default": "https://www.example.com/en/products/ai-terminal",
    },
  },
  openGraph: {
    type: "website",
    title: "AI Finance Terminal | Gerçek Zamanlı Piyasa Analizi",
    description: "Finansal piyasaları derinlemesine analiz edin.",
    images: [{ url: "https://www.example.com/assets/og-cover.jpg", width: 1200, height: 630 }],
  },
  twitter: { card: "summary_large_image" },
};

// Next.js 15+ App Router: params is an async Promise
export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params;
  return {
    title: `${slug.toUpperCase()} | Piyasa Analizi`,
    alternates: { canonical: `https://www.example.com/products/${slug}` },
  };
}
```

---

## 3. Schema.org JSON-LD (XSS-Safe)
In Next.js App Router `<script type="application/ld+json">`, escape `<` via `JSON.stringify(jsonLd).replace(/</g, "\\u003c")`:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://www.example.com/#organization",
      "name": "DCM Development",
      "url": "https://www.example.com",
      "logo": "https://www.example.com/assets/logo.png"
    },
    {
      "@type": "WebSite",
      "@id": "https://www.example.com/#website",
      "url": "https://www.example.com",
      "name": "DCM Development",
      "publisher": { "@id": "https://www.example.com/#organization" },
      "potentialAction": {
        "@type": "SearchAction",
        "target": "https://www.example.com/search?q={search_term_string}",
        "query-input": "required name=search_term_string"
      }
    }
  ]
}
```

---

## 4. Standardized GA4 / GTM DataLayer
```typescript
declare global {
  interface Window {
    dataLayer?: Array<Record<string, unknown>>;
  }
}

export function trackDataLayerEvent(event: string, payload: Record<string, unknown>) {
  if (typeof window !== "undefined") {
    window.dataLayer = window.dataLayer ?? [];
    window.dataLayer.push({ event, ...payload, timestamp: Date.now() });
  }
}
```
