"use client"

import { useState } from "react"
import { Phone, X, Check } from "lucide-react"
import { Button } from "@/components/ui/button"
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog"
import { Label } from "@/components/ui/label"
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"

const WHATSAPP = "5561992129737"

const servicos = [
  { value: "terra", label: "Estrada de Terra" },
  { value: "asfalto", label: "Asfalto" },
]

const periodos = [
  { value: "seg-sex-dia", label: "Segunda a Sexta (08h às 18h)" },
  { value: "seg-sex-noite", label: "Segunda a Sexta (18h às 08h)" },
  { value: "fds-feriado", label: "Sábado, Domingo ou Feriado (18h às 08h)" },
]

function gerarMensagem(servico: string, periodo: string): string {
  const servicoLabel = servicos.find((s) => s.value === servico)?.label || servico
  const periodoLabel = periodos.find((p) => p.value === periodo)?.label || periodo

  const mensagem = `Olá, Bruno! 👋

Gostaria de solicitar uma corrida pela Space Car 061.

📍 *Tipo de via:* ${servicoLabel}
🕐 *Período:* ${periodoLabel}

⚠️ *Informações importantes:*
• Valores válidos apenas em São Sebastião-DF
• Acima de 1 km, acrescenta R$ 5,00 por km adicional

Aguardo retorno. Obrigado!`

  return mensagem
}

interface WhatsAppModalProps {
  children: React.ReactNode
  className?: string
}

export function WhatsAppModal({ children, className }: WhatsAppModalProps) {
  const [open, setOpen] = useState(false)
  const [servico, setServico] = useState<string>("")
  const [periodo, setPeriodo] = useState<string>("")

  const canSend = servico && periodo

  const handleSend = () => {
    if (!canSend) return
    const mensagem = gerarMensagem(servico, periodo)
    const url = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(mensagem)}`
    window.open(url, "_blank")
    setOpen(false)
    setServico("")
    setPeriodo("")
  }

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild className={className}>
        {children}
      </DialogTrigger>
      <DialogContent className="max-w-md border-border bg-card">
        <DialogHeader>
          <DialogTitle className="text-xl">Solicitar Corrida</DialogTitle>
          <DialogDescription>
            Selecione o tipo de via e o período desejado. Uma mensagem será enviada automaticamente para o WhatsApp do
            Bruno.
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-6 py-4">
          <div className="space-y-3">
            <Label className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
              Tipo de Via
            </Label>
            <RadioGroup value={servico} onValueChange={setServico} className="grid grid-cols-2 gap-3">
              {servicos.map((s) => (
                <Label
                  key={s.value}
                  htmlFor={s.value}
                  className={`flex cursor-pointer items-center justify-center gap-2 rounded-lg border p-4 text-center transition ${
                    servico === s.value
                      ? "border-primary bg-primary/10 text-foreground"
                      : "border-border bg-background hover:border-primary/50"
                  }`}
                >
                  <RadioGroupItem value={s.value} id={s.value} className="sr-only" />
                  {servico === s.value && <Check className="h-4 w-4 text-primary" />}
                  <span className="text-sm font-medium">{s.label}</span>
                </Label>
              ))}
            </RadioGroup>
          </div>

          <div className="space-y-3">
            <Label className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">Período</Label>
            <RadioGroup value={periodo} onValueChange={setPeriodo} className="space-y-2">
              {periodos.map((p) => (
                <Label
                  key={p.value}
                  htmlFor={p.value}
                  className={`flex cursor-pointer items-center gap-3 rounded-lg border p-4 transition ${
                    periodo === p.value
                      ? "border-primary bg-primary/10 text-foreground"
                      : "border-border bg-background hover:border-primary/50"
                  }`}
                >
                  <RadioGroupItem value={p.value} id={p.value} className="sr-only" />
                  <div
                    className={`flex h-5 w-5 shrink-0 items-center justify-center rounded-full border ${
                      periodo === p.value ? "border-primary bg-primary" : "border-muted-foreground"
                    }`}
                  >
                    {periodo === p.value && <Check className="h-3 w-3 text-primary-foreground" />}
                  </div>
                  <span className="text-sm font-medium">{p.label}</span>
                </Label>
              ))}
            </RadioGroup>
          </div>

          <div className="rounded-lg border border-primary/30 bg-primary/5 p-3">
            <p className="text-xs leading-relaxed text-muted-foreground">
              <strong className="text-primary">Aviso:</strong> Valores válidos apenas em São Sebastião-DF. Acima de 1
              km, acrescenta R$ 5,00 por km adicional.
            </p>
          </div>
        </div>

        <div className="flex gap-3">
          <Button
            variant="outline"
            className="flex-1 border-border"
            onClick={() => {
              setOpen(false)
              setServico("")
              setPeriodo("")
            }}
          >
            <X className="h-4 w-4" />
            Cancelar
          </Button>
          <Button
            className="flex-1 bg-primary text-primary-foreground hover:bg-primary/90"
            onClick={handleSend}
            disabled={!canSend}
          >
            <Phone className="h-4 w-4" />
            Enviar no WhatsApp
          </Button>
        </div>
      </DialogContent>
    </Dialog>
  )
}
