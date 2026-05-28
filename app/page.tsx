import Image from "next/image"
import {
  Shield,
  Clock,
  MapPin,
  DollarSign,
  Phone,
  Instagram,
  AlertTriangle,
  Car,
  Sun,
  Moon,
  CalendarDays,
} from "lucide-react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader } from "@/components/ui/card"
import { WhatsAppModal } from "@/components/whatsapp-modal"
import { FareSimulator } from "@/components/fare-simulator"

const LOGO_URL =
  "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Max_a_Deixe_s%C3%B3_a_logo-V4NtSRgUT4C4MG3s5oU8BB0AzNpTOZ.png"
const HERO_URL =
  "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Max_a_Quero_que_voc%C3%AA_fa%C3%A7a_%20%287%29-HW4tFLo9Z3R2WDbCbNWkelaL8FSYjW.png"
const BRUNO_URL =
  "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Screenshot_2026-05-23-10-35-36-594_com.instagram.android-jHaFnZBl6PbzX8kYPO9c426UPHOfnd.jpg"
const CAR_URL =
  "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/model_main_webp_comprar-attractive-1-0_bdd1f6297b.png.webp-F7pxvpJxq8YWneTgy6e11bDFWEQJXa.png"

const PHONE_DISPLAY = "(61) 99212-9737"

type Tariff = {
  title: string
  schedule: string
  icon: React.ReactNode
  terra: string
  asfalto: string
  highlight?: boolean
}

const tariffs: Tariff[] = [
  {
    title: "Segunda a Sexta",
    schedule: "08h às 18h",
    icon: <Sun className="h-5 w-5" />,
    terra: "17,00",
    asfalto: "12,00",
  },
  {
    title: "Segunda a Sexta",
    schedule: "18h às 08h",
    icon: <Moon className="h-5 w-5" />,
    terra: "20,00",
    asfalto: "15,00",
    highlight: true,
  },
  {
    title: "Sábado, Domingo e Feriado",
    schedule: "18h às 08h",
    icon: <CalendarDays className="h-5 w-5" />,
    terra: "20,00",
    asfalto: "15,00",
  },
]

export default function Page() {
  return (
    <main className="min-h-screen bg-background text-foreground">
      <header className="sticky top-0 z-40 border-b border-border/60 bg-background/85 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
          <div className="flex items-center gap-3">
            <div className="relative h-10 w-10 overflow-hidden rounded-full ring-2 ring-primary/60">
              <Image src={LOGO_URL || "/placeholder.svg"} alt="Logo Space Car 061" fill className="object-cover" />
            </div>
            <div className="leading-tight">
              <p className="text-sm font-bold tracking-wider">SPACE CAR 061</p>
              <p className="text-xs text-muted-foreground">Motorista Bruno</p>
            </div>
          </div>
          <WhatsAppModal>
            <Button size="sm" className="bg-primary text-primary-foreground hover:bg-primary/90">
              <Phone className="h-4 w-4" />
              <span className="hidden sm:inline">Solicitar corrida</span>
              <span className="sm:hidden">Chamar</span>
            </Button>
          </WhatsAppModal>
        </div>
      </header>

      <section className="relative overflow-hidden border-b border-border/60">
        <div
          className="absolute inset-0 -z-10 opacity-30"
          style={{
            background:
              "radial-gradient(circle at 20% 20%, oklch(0.45 0.2 27) 0%, transparent 55%), radial-gradient(circle at 80% 80%, oklch(0.4 0.18 27) 0%, transparent 50%)",
          }}
          aria-hidden="true"
        />
        <div className="mx-auto grid max-w-6xl items-center gap-10 px-4 py-12 md:grid-cols-2 md:py-20">
          <div className="space-y-6">
            <div className="inline-flex items-center gap-2 rounded-full border border-primary/40 bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
              <span className="relative flex h-2 w-2">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-primary opacity-75" />
                <span className="relative inline-flex h-2 w-2 rounded-full bg-primary" />
              </span>
              Disponível em São Sebastião-DF
            </div>
            <h1 className="text-balance font-sans text-4xl font-extrabold leading-tight tracking-tight md:text-6xl">
              Vá com segurança, <span className="text-primary">vá com Bruno</span>
            </h1>
            <p className="text-pretty text-base leading-relaxed text-muted-foreground md:text-lg">
              Motorista da Space Car 061. Transporte com pontualidade, conhecimento da região e preços acessíveis para
              levar você onde precisar com tranquilidade.
            </p>
            <div className="flex flex-wrap gap-3">
              <WhatsAppModal>
                <Button size="lg" className="bg-primary text-primary-foreground hover:bg-primary/90">
                  <Phone className="h-4 w-4" />
                  WhatsApp {PHONE_DISPLAY}
                </Button>
              </WhatsAppModal>
              <Button
                asChild
                size="lg"
                variant="outline"
                className="border-border bg-transparent hover:bg-secondary"
              >
                <a href="https://instagram.com/spacecar061" target="_blank" rel="noreferrer">
                  <Instagram className="h-4 w-4" />
                  @spacecar061
                </a>
              </Button>
            </div>
          </div>
          <div className="relative">
            <div className="overflow-hidden rounded-2xl border border-border/60 bg-card shadow-2xl">
              <Image
                src={HERO_URL || "/placeholder.svg"}
                alt="Bruno, motorista da Space Car 061"
                width={1240}
                height={1240}
                className="h-auto w-full"
                priority
              />
            </div>
          </div>
        </div>
      </section>

      <section className="border-b border-border/60 bg-card/40">
        <div className="mx-auto max-w-6xl px-4 py-12">
          <div className="grid grid-cols-2 gap-4 md:grid-cols-4">
            {[
              { icon: <Shield className="h-6 w-6" />, title: "Segurança", desc: "Em 1º lugar" },
              { icon: <Clock className="h-6 w-6" />, title: "Pontualidade", desc: "E compromisso" },
              { icon: <MapPin className="h-6 w-6" />, title: "Conhecimento", desc: "E confiança" },
              { icon: <DollarSign className="h-6 w-6" />, title: "Preços", desc: "Acessíveis" },
            ].map((f) => (
              <Card key={f.title} className="border-border/60 bg-card">
                <CardContent className="flex flex-col items-center gap-2 p-4 text-center md:p-6">
                  <div className="flex h-12 w-12 items-center justify-center rounded-full bg-primary/15 text-primary">
                    {f.icon}
                  </div>
                  <p className="text-sm font-bold uppercase tracking-wide">{f.title}</p>
                  <p className="text-xs text-muted-foreground">{f.desc}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      <section id="sobre" className="border-b border-border/60">
        <div className="mx-auto grid max-w-6xl items-center gap-10 px-4 py-16 md:grid-cols-[1fr_1.2fr]">
          <div className="relative mx-auto aspect-square w-full max-w-sm overflow-hidden rounded-2xl border border-border/60">
            <Image src={BRUNO_URL || "/placeholder.svg"} alt="Foto do motorista Bruno" fill className="object-cover" />
          </div>
          <div className="space-y-5">
            <p className="text-sm font-semibold uppercase tracking-[0.2em] text-primary">Quem é o Bruno</p>
            <h2 className="text-balance text-3xl font-bold tracking-tight md:text-4xl">
              Um motorista que você pode confiar
            </h2>
            <p className="text-pretty leading-relaxed text-muted-foreground">
              Bruno é motorista da Space Car 061 e atende toda a região de São Sebastião-DF. Com experiência nas vias da
              cidade — tanto no asfalto quanto nas estradas de terra — ele oferece um serviço pontual, seguro e com
              preços justos para o dia a dia.
            </p>
            <div className="grid gap-3 sm:grid-cols-2">
              <div className="flex items-start gap-3 rounded-lg border border-border/60 bg-card p-4">
                <Car className="mt-0.5 h-5 w-5 shrink-0 text-primary" />
                <div>
                  <p className="text-sm font-semibold">Veículo confortável</p>
                  <p className="text-xs text-muted-foreground">Limpo, seguro e bem cuidado</p>
                </div>
              </div>
              <div className="flex items-start gap-3 rounded-lg border border-border/60 bg-card p-4">
                <MapPin className="mt-0.5 h-5 w-5 shrink-0 text-primary" />
                <div>
                  <p className="text-sm font-semibold">Atende São Sebastião-DF</p>
                  <p className="text-xs text-muted-foreground">Conhecimento total da região</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section id="valores" className="border-b border-border/60 bg-card/30">
        <div className="mx-auto max-w-6xl px-4 py-16">
          <div className="mx-auto mb-10 max-w-2xl text-center">
            <p className="text-sm font-semibold uppercase tracking-[0.2em] text-primary">Tabela de Valores</p>
            <h2 className="mt-2 text-balance text-3xl font-bold tracking-tight md:text-4xl">
              Preços claros, sem surpresas
            </h2>
            <p className="mt-3 text-pretty text-muted-foreground">
              Confira os valores conforme o dia, horário e tipo de via. Todos os preços são para corridas em São
              Sebastião-DF.
            </p>
          </div>

          <div className="grid gap-5 md:grid-cols-3">
            {tariffs.map((t, i) => (
              <Card
                key={i}
                className={`relative overflow-hidden border-border/60 bg-card transition ${
                  t.highlight ? "ring-2 ring-primary" : ""
                }`}
              >
                {t.highlight && (
                  <div className="absolute right-3 top-3 rounded-full bg-primary px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-primary-foreground">
                    Noturno
                  </div>
                )}
                <CardHeader className="space-y-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-primary/15 text-primary">
                    {t.icon}
                  </div>
                  <div>
                    <p className="text-xs font-medium uppercase tracking-wider text-muted-foreground">{t.title}</p>
                    <p className="text-xl font-bold">{t.schedule}</p>
                  </div>
                </CardHeader>
                <CardContent className="space-y-3">
                  <div className="rounded-lg border border-border/60 bg-background/50 p-4">
                    <p className="text-xs uppercase tracking-wider text-muted-foreground">Estrada de Terra</p>
                    <p className="mt-1 text-2xl font-extrabold">
                      <span className="text-sm font-semibold text-muted-foreground">a partir de</span>{" "}
                      <span className="text-primary">R$ {t.terra}</span>
                    </p>
                  </div>
                  <div className="rounded-lg border border-border/60 bg-background/50 p-4">
                    <p className="text-xs uppercase tracking-wider text-muted-foreground">Asfalto</p>
                    <p className="mt-1 text-2xl font-extrabold">
                      <span className="text-sm font-semibold text-muted-foreground">a partir de</span>{" "}
                      <span className="text-primary">R$ {t.asfalto}</span>
                    </p>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>

          <div className="mt-8 grid gap-4 md:grid-cols-2">
            <div className="flex items-start gap-3 rounded-xl border border-primary/40 bg-primary/10 p-5">
              <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-primary" />
              <div>
                <p className="text-sm font-bold uppercase tracking-wider text-primary">Atenção</p>
                <p className="mt-1 text-sm leading-relaxed">
                  Os valores são válidos <strong>apenas em São Sebastião-DF</strong>.
                </p>
              </div>
            </div>
            <div className="flex items-start gap-3 rounded-xl border border-primary/40 bg-primary/10 p-5">
              <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-primary" />
              <div>
                <p className="text-sm font-bold uppercase tracking-wider text-primary">Quilometragem</p>
                <p className="mt-1 text-sm leading-relaxed">
                  Acima de 1 km, acrescenta <strong>R$ 5,00 por km</strong> adicional.
                </p>
              </div>
            </div>
          </div>

          <div className="mt-10">
            <FareSimulator />
          </div>
        </div>
      </section>

      <section className="border-b border-border/60">
        <div className="mx-auto grid max-w-6xl items-center gap-8 px-4 py-16 md:grid-cols-2">
          <div className="space-y-4">
            <p className="text-sm font-semibold uppercase tracking-[0.2em] text-primary">Conforto e Segurança</p>
            <h2 className="text-balance text-3xl font-bold tracking-tight md:text-4xl">
              Veículo limpo, ágil e preparado para a região
            </h2>
            <p className="text-pretty leading-relaxed text-muted-foreground">
              Ideal para o dia a dia em São Sebastião-DF, o veículo da Space Car 061 está sempre revisado e pronto para
              te levar com segurança — seja no asfalto ou na estrada de terra.
            </p>
            <WhatsAppModal>
              <Button size="lg" className="bg-primary text-primary-foreground hover:bg-primary/90">
                <Phone className="h-4 w-4" />
                Solicitar corrida agora
              </Button>
            </WhatsAppModal>
          </div>
          <div className="relative flex items-center justify-center rounded-2xl border border-border/60 bg-gradient-to-br from-card to-background p-8">
            <Image
              src={CAR_URL || "/placeholder.svg"}
              alt="Veículo Space Car 061"
              width={560}
              height={400}
              className="h-auto w-full max-w-md object-contain"
            />
          </div>
        </div>
      </section>

      <section id="contato" className="bg-gradient-to-b from-background to-card/40">
        <div className="mx-auto max-w-4xl px-4 py-16 text-center">
          <div className="relative mx-auto mb-6 h-20 w-20 overflow-hidden rounded-full ring-4 ring-primary/40">
            <Image src={LOGO_URL || "/placeholder.svg"} alt="Logo Space Car 061" fill className="object-cover" />
          </div>
          <h2 className="text-balance text-3xl font-bold tracking-tight md:text-4xl">
            Precisa de uma corrida agora?
          </h2>
          <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">
            Entre em contato pelo WhatsApp ou pelo Instagram e solicite sua corrida com Bruno.
          </p>
          <div className="mt-8 grid gap-4 sm:grid-cols-2">
            <WhatsAppModal>
              <button
                type="button"
                className="group flex w-full items-center gap-4 rounded-xl border border-border/60 bg-card p-5 text-left transition hover:border-primary"
              >
                <div className="flex h-12 w-12 items-center justify-center rounded-full bg-primary/15 text-primary transition group-hover:bg-primary group-hover:text-primary-foreground">
                  <Phone className="h-5 w-5" />
                </div>
                <div>
                  <p className="text-xs uppercase tracking-wider text-muted-foreground">WhatsApp — Bruno</p>
                  <p className="text-lg font-bold">{PHONE_DISPLAY}</p>
                </div>
              </button>
            </WhatsAppModal>
            <a
              href="https://instagram.com/spacecar061"
              target="_blank"
              rel="noreferrer"
              className="group flex items-center gap-4 rounded-xl border border-border/60 bg-card p-5 text-left transition hover:border-primary"
            >
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-primary/15 text-primary transition group-hover:bg-primary group-hover:text-primary-foreground">
                <Instagram className="h-5 w-5" />
              </div>
              <div>
                <p className="text-xs uppercase tracking-wider text-muted-foreground">Instagram</p>
                <p className="text-lg font-bold">@spacecar061</p>
              </div>
            </a>
          </div>
        </div>
      </section>

      <footer className="border-t border-border/60 bg-background">
        <div className="mx-auto flex max-w-6xl flex-col items-center justify-between gap-3 px-4 py-6 text-center text-xs text-muted-foreground md:flex-row md:text-left">
          <p>© {new Date().getFullYear()} Space Car 061 — Bruno. Todos os direitos reservados.</p>
          <p>São Sebastião-DF</p>
        </div>
      </footer>
    </main>
  )
}
