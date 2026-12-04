from flask import Flask, render_template, request, redirect, url_for, flash
import banco

app = Flask(__name__)
app.secret_key = "chave-secreta-troque-em-producao"

banco.criar_tabela()


@app.route("/")
def lista():
    busca = request.args.get("busca", "").strip()
    clientes = banco.listar(busca)
    return render_template("lista.html", clientes=clientes, busca=busca)


@app.route("/novo", methods=["GET", "POST"])
def novo():
    if request.method == "POST":
        nome = request.form["nome"].strip()
        email = request.form["email"].strip()
        telefone = request.form.get("telefone", "").strip()
        cidade = request.form.get("cidade", "").strip()

        if not nome or not email:
            flash("Nome e e-mail são obrigatórios.", "erro")
            return redirect(url_for("novo"))

        if banco.inserir(nome, email, telefone, cidade):
            flash("Cliente cadastrado com sucesso!", "ok")
            return redirect(url_for("lista"))
        else:
            flash("Este e-mail já está cadastrado.", "erro")
            return redirect(url_for("novo"))

    return render_template("formulario.html", cliente=None)


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    cliente = banco.buscar_por_id(id)
    if not cliente:
        flash("Cliente não encontrado.", "erro")
        return redirect(url_for("lista"))

    if request.method == "POST":
        nome = request.form["nome"].strip()
        email = request.form["email"].strip()
        telefone = request.form.get("telefone", "").strip()
        cidade = request.form.get("cidade", "").strip()

        if not nome or not email:
            flash("Nome e e-mail são obrigatórios.", "erro")
            return redirect(url_for("editar", id=id))

        if banco.atualizar(id, nome, email, telefone, cidade):
            flash("Cliente atualizado!", "ok")
            return redirect(url_for("lista"))
        else:
            flash("Este e-mail já está cadastrado em outro cliente.", "erro")
            return redirect(url_for("editar", id=id))

    return render_template("formulario.html", cliente=cliente)


@app.route("/excluir/<int:id>")
def excluir(id):
    banco.excluir(id)
    flash("Cliente excluído.", "ok")
    return redirect(url_for("lista"))


@app.route("/alternar/<int:id>")
def alternar(id):
    banco.alternar_ativo(id)
    return redirect(url_for("lista"))


if __name__ == "__main__":
    app.run(debug=True)