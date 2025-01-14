const express = require("express");
const bodyParser = require("body-parser");
const nodemailer = require("nodemailer");
const mysql = require("mysql2");
const cors = require("cors");
require("dotenv").config();

const app = express();
app.use(bodyParser.urlencoded({ extended: true, limit: "1024mb" }));
app.use(bodyParser.json({ limit: "1024mb" }));
app.use(cors());
/* app.use(
  cors({
    origin: [process.env.URL_ORIGIN],
    methods: ["GET", "POST", "PUT", "DELETE"],
  })
); */

const db = mysql.createPool({
  host: "localhost",
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME,
});

const transporter = nodemailer.createTransport({
  service: "Gmail",
  auth: {
    user: process.env.EMAIL,
    pass: process.env.EMAIL_PASSWORD,
  },
});

const emailTemplate = (email) =>
  `
  <div style="font-family: Arial, sans-serif; text-align: center; background-color: #f9f9f9; padding: 20px;">
    <div style="max-width: 600px; margin: auto; background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);">
      <h2 style="color: #333333;">Bienvenue dans notre Newsletter!</h2>
      <p style="color: #555555;">Merci de vous être abonné à notre newsletter avec l'adresse -> <strong>${email}</strong></p>
      <p style="color: #555555;">Nous espérons que vous apprécierez notre contenu.</p>
      <p style="color: #555555;">Meilleures salutations,</p>
      <p style="color: #555555;">L'équipe de <a href="https://www.jsdgrandslacs.org/" style="color: #e74c3c; text-decoration: none;">JSD Grands Lacs</a></p>
      <hr style="border: 0; border-top: 1px solid #eeeeee; margin: 20px 0;">
      <p style="color: #999999;">Si vous ne souhaitez plus recevoir nos emails, vous pouvez vous <a href="http://localhost:3000/api/unsubscribe?email=${email}" style="color: #e74c3c; text-decoration: none;">désabonner ici</a>.</p>
    </div>
  </div>
`;
const emailTemplateNews = (email, titre, document, contents) =>
  `
  <div style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px;">
    <div style="max-width: 800px; margin: auto; background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);">
      <h2 style="color: #333333; text-align: center;">${titre}</h2>
      <p style="color: #555555;">${contents}</p>
      <p style="color: #555555;">Vous pouvez également consulter le document associé : <a href="${document}">Voir le document</a></p>
      <hr style="border: 0; border-top: 1px solid #eeeeee; margin: 20px 0;">
      <p style="color: #555555;">Meilleures salutations,</p>
      <p style="color: #555555;">L'équipe de <a href="https://www.jsdgrandslacs.org/" style="color: #e74c3c; text-decoration: none;">JSD Grands Lacs</a></p>
      <p style="color: #999999;">Si vous ne souhaitez plus recevoir nos emails, vous pouvez vous <a href="http://localhost:3000/api/unsubscribe?email=${email}" style="color: #e74c3c; text-decoration: none;">désabonner ici</a>.</p>
    </div>
  </div>
`;

const valideEmail = (email) => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
};
app.get("/", (req, res) => {
  return res.status(200).send("Checking API => Passed successfully");
});

// ================================================================================================ //
app.get("/api/user", (req, res) => {
  const query = "SELECT * FROM abonnes";
  db.query(query, (err, results) => {
    if (err) {
      return res
        .status(500)
        .json({ Status: false, Erreur: "Erreur de la requête" });
    }
    return res.status(200).json({ nombre: results.length, abonnes: results });
  });
});

app.post("/api/user/ajout", (req, res) => {
  const { email } = req.body;

  if (!email) {
    return res.status(400).json({ message: "L'email est requis" });
  }

  if (!valideEmail(email)) {
    return res.status(400).json({ message: "Adresse email invalide" });
  }

  const search = "SELECT * FROM abonnes WHERE email = ?";
  db.query(search, [email], (erreur, resultat) => {
    if (erreur) {
      return res
        .status(500)
        .json({ message: "Erreur lors de la vérification de l'email" });
    }

    if (resultat.length > 0) {
      return res.status(400).json({
        message: "Cette adresse mail est déjà ajoutée à la base de données",
      });
    }

    const query = "INSERT INTO abonnes (email) VALUES (?)";
    db.query(query, [email], (error) => {
      if (error) {
        return res.status(500).json({
          message:
            "Erreur lors de l'ajout de cette adresse mail, veuillez réessayer",
        });
      }

      return res
        .status(200)
        .json({ message: "Adresse mail ajoutée avec succès!" });
    });
  });
});

app.delete("/api/user/supprimer/:id", (req, res) => {
  const { id } = req.params;

  const query = "DELETE FROM abonnes WHERE id = ?";

  db.query(query, [id], (err, result) => {
    if (err) {
      return res.status(500).json("Erreur lors de la suppression de l'email");
    }
    if (result.affectedRows > 0) {
      res.status(200).json("Email supprimé avec succès ");
    } else {
      res.status(404).json("Email non trouvée");
    }
  });
});

app.put("/api/user/modifier/:id", (req, res) => {
  const { id } = req.params;
  const { nomUser, email } = req.body;

  if (!email) {
    return res.status(400).json("L'email doit être renseigner");
  }

  if (!valideEmail(email)) {
    return res.status(400).json({ message: "Adresse email invalide" });
  }

  const query = "UPDATE abonnes SET email = ? WHERE id = ?";

  db.query(query, [email, id], (err, result) => {
    if (err) {
      return res
        .status(500)
        .json({ message: "Erreur lors de la modification des informations" });
    }

    if (result.affectedRows > 0) {
      res.status(200).json({ message: "Email modifié avec succès" });
    } else {
      res.status(404).json({ message: "Email non trouvée" });
    }
  });
});

// ========================================================================================== //

app.get("/api/news", (req, res) => {
  const sql = "SELECT * FROM news";
  db.query(sql, (err, result) => {
    if (err) {
      return res.status(500).json(err);
    }
    return res.status(200).json(result);
  });
});
app.post("/api/subscribe", (req, res) => {
  const { email } = req.body;

  if (!email) {
    return res.status(400).json("L'email est requis");
  }

  if (!valideEmail(email)) {
    return res.status(400).json({ message: "Adresse email invalide" });
  }

  const rechercheQuery = "SELECT * FROM abonnes WHERE email = ?";
  db.query(rechercheQuery, [email], (error, results) => {
    if (error) {
      return res
        .status(500)
        .json({ message: "Erreur lors de la vérification de l'email" });
    }

    if (results.length > 0) {
      return res.status(400).json({ message: "Vous vous êtes déjà abonné" });
    }

    const ajoutQuery = "INSERT INTO abonnes (email) VALUES (?)";
    db.query(ajoutQuery, [email], (error, results) => {
      if (error) {
        return res.status(500).json({ message: "Erreur lors de l'abonnement" });
      }

      const mailOptions = {
        from: process.env.EMAIL,
        to: email,
        subject: "Confirmation de votre abonnement à notre newsletter",
        html: emailTemplate(email),
      };

      transporter.sendMail(mailOptions, (error, info) => {
        if (error) {
          return res.status(500).json({
            message: "Erreur lors de l'envoi de l'email de confirmation",
          });
        }
        res.status(201).json({
          message:
            "Abonné avec succès! Un email de confirmation vous a été envoyé.",
        });
      });
    });
  });
});

app.post("/api/send-newsletter", (req, res) => {
  const { subject, text } = req.body;

  if (!subject || !text) {
    return res
      .status(400)
      .json({ message: "Le sujet et le texte sont requis" });
  }

  const query = "SELECT email FROM abonnes";

  db.query(query, (error, results) => {
    if (error) {
      return res
        .status(400)
        .json({ message: "Erreur lors de la récupération des abonnés" });
    }

    const emails = results.map((row) => row.email);
    const abonnes = results.map((row) => row.id);

    if (emails.length === 0) {
      return res.status(400).json({ message: "Aucun abonné trouvé" });
    }

    const mailOptions = {
      from: process.env.EMAIL,
      bcc: emails.join(","),
      subject,
      text,
    };

    transporter.sendMail(mailOptions, (error, info) => {
      if (error) {
        return res
          .status(400)
          .json({ message: "Erreur lors de l'envoi de la newsletter" });
      }

      const save =
        "INSERT INTO news (titre, contenu, statut) VALUES (?, ?, 'publie')";

      db.query(save, [subject, text], (erreur, success) => {
        if (erreur) {
          return res
            .status(500)
            .json({ message: "Erreur lors de la sauvegarde de la newsletter" });
        }
        const id_news = results.insertId;
        const backupQuery = "INSERT INTO envois (id_abonne, id_news) VALUES ?";
        const backupData = abonnes.map((id_abonne) => [id_abonne, id_news]);

        db.query(backupQuery, [backupData], (backErr) => {
          if (backErr) {
            return res.status(500).json({
              message:
                "Newsletter envoyée mais erreur lors de l'enregistrement des envois",
            });
          }
        });
        res.status(200).json({
          message: "Newsletter envoyée et sauvegardée avec succès",
          info: success,
        });
      });
    });
  });
});

app.post("/api/submit-newsletter", (req, res) => {
  const { titre, document, contents } = req.body;
  // contents = contents.summernote('code');

  if (!titre || !contents) {
    return res
      .status(400)
      .json({ message: "Le titre et le contenu sont requis" });
  }

  const query = "SELECT id, email FROM abonnes";

  db.query(query, (error, results) => {
    if (error) {
      return res
        .status(500)
        .json({ message: "Erreur lors de la récupération des abonnés" });
    }

    const emails = results.map((row) => row.email);
    const abonnes = results.map((row) => row.id);

    if (emails.length === 0) {
      return res.status(400).json({ message: "Aucun abonné trouvé" });
    }

    const mailOptions = {
      from: process.env.EMAIL,
      bcc: emails.join(","),
      subject: titre,
      html: emailTemplateNews("", titre, document, contents),
    };

    transporter.sendMail(mailOptions, (error) => {
      if (error) {
        return res
          .status(500)
          .json({ message: "Erreur lors de l'envoi de la newsletter" });
      }

      const save =
        "INSERT INTO news (titre, contenu, statut) VALUES (?, ?, 'publie')";
      db.query(save, [titre, document, contents], (erreur, success) => {
        if (erreur) {
          return res
            .status(500)
            .json({ message: "Erreur lors de la sauvegarde de la newsletter" });
        }
        const id_news = success.insertId;
        const backupQuery = "INSERT INTO envois (id_abonne, id_news) VALUES ?";
        const backupData = abonnes.map((id_abonne) => [id_abonne, id_news]);

        db.query(backupQuery, [backupData], (backErr) => {
          if (backErr) {
            return res.status(500).json({
              message:
                "Newsletter envoyée mais erreur lors de l'enregistrement des envois",
            });
          }
          return res.status(200).json({
            message: "Newsletter envoyée et sauvegardée avec succès",
            info: success,
          });
        });
      });
      // res.status(200).json({ message: "Newsletter envoyée avec succès!" });
      // res.redirect(
      //   "http://127.0.0.1:8000/admin/newsletter.html?success=true"
      // );
    });
  });
});

app.get("/api/unsubscribe", (req, res) => {
  const email = req.query;

  if (!email) {
    return res
      .status(400)
      .json({ message: "L'email est requis pour se désabonner." });
  }

  res.send(`
    <title>JSD Grands Lacs | Se désabonner</title>
    <div style="width: 100%; height: 90vh; display: flex; justify-content: center; align-items: center;">
    <div style="font-family: Arial, sans-serif; text-align: center; padding: 20px;">
      <div style="max-width: 600px; margin: auto; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1); background-color: #ffffff;">
        <h2 style="color: #333333;">Êtes-vous sûr de vouloir vous désabonner de notre newsletter?</h2>
        <p style="color: #555555;">Si vous ne souhaitez plus recevoir nos emails, vous pouvez vous désabonner en cliquant sur le bouton ci-dessous.</p>
        <form method="POST" action="/api/unsubscribe/confirm?email=${email}" style="display: inline;">
          <button type="submit" style="background-color: #e74c3c; color: #fff; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer;">Confirmer</button>
        </form>
        <a href="https://jsdgrandslacs.org/" style="background-color: #f9f9f9; color: #333333; padding: 10px 20px; border: none; border-radius: 5px; text-decoration: none; display: inline-block; margin-left: 10px;">Annuler</a>
      </div>
    </div>
    </div>
  `);
});

app.post("/api/unsubscribe/confirm", (req, res) => {
  const email = req.query.email;

  if (!email) {
    return res
      .status(400)
      .json({ message: "L'email est requis pour se désabonner." });
  }

  const deleteQuery = "DELETE FROM abonnes WHERE email = ?";

  db.query(deleteQuery, [email], (error, results) => {
    if (error) {
      return res
        .status(500)
        .json({ message: "Erreur lors de la suppression de l'email" });
    }

    res.send(`
      <div style="font-family: Arial, sans-serif; text-align: center; padding: 20px;">
        <div style="max-width: 600px; margin: auto; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1); background-color: #ffffff;">
          <h2 style="color: #333333;">Vous avez été désabonné</h2>
          <p style="color: #555555;">Vous avez été désabonné avec succès de notre newsletter.</p>
          <p style="color: #555555;">Merci de nous avoir suivi. Nous espérons vous revoir bientôt.</p>
          <p style="color: #555555;">Meilleures salutations,</p>
          <p style="color: #555555;">L'équipe de <a href="https://www.jsdgrandslacs.org/" style="color: #e74c3c; text-decoration: none;">JSD Grands Lacs</a></p>
          <a href="https://jsdgrandslacs.org/" style="background-color: #e74c3c; color: #fff; padding: 10px 20px; border: none; border-radius: 5px; text-decoration: none; display: inline-block;">Retour au site</a>
        </div>
      </div>
    `);
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
