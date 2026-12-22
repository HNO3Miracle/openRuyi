# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name crypto_box
%global full_version 0.9.1
%global pkgname crypto-box-0.9

Name:           rust-crypto-box-0.9
Version:        0.9.1
Release:        %autorelease
Summary:        Rust crate "crypto_box"
License:        Apache-2.0 OR MIT
URL:            https://github.com/RustCrypto/nacl-compat
#!RemoteAsset:  sha256:16182b4f39a82ec8a6851155cc4c0cda3065bb1db33651726a29e1951de0f009
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aead-0.5) >= 0.5.2
Requires:       crate(crypto-secretbox-0.1) >= 0.1.1
Requires:       crate(curve25519-dalek-4/zeroize) >= 4.0.0
Requires:       crate(subtle-2) >= 2.0.0
Requires:       crate(zeroize-1) >= 1.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "crypto_box"

%package     -n %{name}+alloc
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "alloc"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/alloc) >= 0.5.2
Provides:       crate(%{pkgname}/alloc) = %{version}

%description -n %{name}+alloc
This metapackage enables feature "alloc" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+chacha20
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "chacha20"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(chacha20-0.9/default) >= 0.9.0
Requires:       crate(crypto-secretbox-0.1/chacha20) >= 0.1.1
Provides:       crate(%{pkgname}/chacha20) = %{version}

%description -n %{name}+chacha20
This metapackage enables feature "chacha20" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/getrandom) = %{version}
Requires:       crate(%{pkgname}/salsa20) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+getrandom
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "getrandom"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/rand-core) = %{version}
Requires:       crate(aead-0.5/getrandom) >= 0.5.2
Provides:       crate(%{pkgname}/getrandom) = %{version}

%description -n %{name}+getrandom
This metapackage enables feature "getrandom" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+heapless
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "heapless"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/heapless) >= 0.5.2
Provides:       crate(%{pkgname}/heapless) = %{version}

%description -n %{name}+heapless
This metapackage enables feature "heapless" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rand-core
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "rand_core"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/rand-core) >= 0.5.2
Provides:       crate(%{pkgname}/rand-core) = %{version}

%description -n %{name}+rand-core
This metapackage enables feature "rand_core" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+salsa20
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "salsa20"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(crypto-secretbox-0.1/salsa20) >= 0.1.1
Requires:       crate(salsa20-0.10/default) >= 0.10.0
Provides:       crate(%{pkgname}/salsa20) = %{version}

%description -n %{name}+salsa20
This metapackage enables feature "salsa20" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+seal
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "seal"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(blake2-0.10) >= 0.10.0
Provides:       crate(%{pkgname}/seal) = %{version}

%description -n %{name}+seal
This metapackage enables feature "seal" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serdect-0.2) >= 0.2.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Pure Rust implementation of NaCl's crypto_box public-key authenticated encryption primitive which combines the X25519 Elliptic Curve Diffie-Hellman function and the XSalsa20Poly1305 authenticated encryption cipher - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aead-0.5/std) >= 0.5.2
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust crypto_box crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
