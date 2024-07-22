const express = require("express");
const bodyParser = require("body-parser");
const nodemailer = require("nodemailer");
const mysql = require("mysql2");
const cors = require("cors");
require("dotenv").config();

const app = express();
app.use(bodyParser.json());
app.use(cors());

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

const desabonnementEmailTemplate = (email) =>
  `
  <div style="font-family: Arial, sans-serif; text-align: center; background-color: #f9f9f9; padding: 20px;">
    <div style="max-width: 600px; margin: auto; background-color: #ffffff; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);">
      <h2 style="color: #333333;">Désinscription de notre Newsletter</h2>
      <p style="color: #555555;">Cher(chère) <strong>${email}</strong>, Vous avez été désabonné de notre newsletter</p>
      <p style="color: #555555;">Nous sommes désolés de vous voir partir. Si c'était une erreur, vous pouvez toujours vous réabonner sur notre site.</p>
      <p style="color: #555555;">Meilleures salutations,</p>
      <p style="color: #555555;">L'équipe de <a href="https://www.jsdgrandslacs.org/" style="color: #e74c3c; text-decoration: none;">JSD Grands Lacs</a></p>
    </div>
  </div>
`;

app.post("/api/subscribe", (req, res) => {
  const { email } = req.body;

  if (!email) {
    return res.status(400).send("L'email est requis");
  }

  const rechercheQuery = "SELECT * FROM abonnes WHERE email = ?";
  db.query(rechercheQuery, [email], (error, results) => {
    if (error) {
      return res.status(500).send("Erreur lors de la vérification de l'email");
    }

    if (results.length > 0) {
      return res.status(400).send("Vous vous êtes déjà abonné");
    }

    const ajoutQuery = "INSERT INTO abonnes (email) VALUES (?)";
    db.query(ajoutQuery, [email], (error, results) => {
      if (error) {
        return res.status(500).send("Erreur lors de l'abonnement");
      }

      const mailOptions = {
        from: process.env.EMAIL,
        to: email,
        subject: "Confirmation de votre abonnement à notre newsletter",
        html: emailTemplate(email),
      };

      transporter.sendMail(mailOptions, (error, info) => {
        if (error) {
          return res
            .status(500)
            .send("Erreur lors de l'envoi de l'email de confirmation");
        }
        res
          .status(201)
          .send(
            "Abonné avec succès! Un email de confirmation vous a été envoyé."
          );
      });
    });
  });
});

app.post("/api/send-newsletter", (req, res) => {
  const { subject, text } = req.body;

  if (!subject || !text) {
    return res.status(400).send("Le sujet et le texte sont requis");
  }

  const query = "SELECT email FROM abonnes";

  db.query(query, (error, results) => {
    if (error) {
      return res.status(400).send("Erreur lors de la récupération des abonnés");
    }

    const emails = results.map((row) => row.email);

    const mailOptions = {
      from: process.env.EMAIL,
      bcc: emails.join(","),
      subject,
      text,
    };

    transporter.sendMail(mailOptions, (error, info) => {
      if (error) {
        return res.status(400).send("Erreur lors de l'envoi de la newsletter");
      }
      res.status(200).send("Newsletter envoyée avec succès!");
    });
  });
});

app.get("/api/unsubscribe", (req, res) => {
  const { email } = req.query;

  if (!email) {
    return res.status(400).send("L'email est requis");
  }

  const rechercheQuery = "SELECT * FROM abonnes WHERE email = ?";
  db.query(rechercheQuery, [email], (error, results) => {
    if (error) {
      return res.status(500).send("Erreur lors de la vérification de l'email");
    }

    if (results.length === 0) {
      return res.status(400).send("Vous n'êtes pas abonné à notre newsletter");
    }

    const suppressionQuery = "DELETE FROM abonnes WHERE email = ?";
    db.query(suppressionQuery, [email], (error, results) => {
      if (error) {
        return res.status(500).send("Erreur lors de la désinscription");
      }

      const mailOptions = {
        from: process.env.EMAIL,
        to: email,
        subject: "Confirmation de désinscription à notre newsletter",
        html: desabonnementEmailTemplate(email),
      };

      transporter.sendMail(mailOptions, (error, info) => {
        if (error) {
          return res
            .status(500)
            .send(
              "Vous vous êtes désabonné avec succès, mais une erreur est survenue lors de l'envoi de l'email de confirmation."
            );
        }
        res
          .status(200)
          .send(
            "Vous vous êtes désabonné avec succès et un email de confirmation a été envoyé."
          );
      });
    });
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
